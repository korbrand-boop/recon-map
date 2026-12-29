"""CLI: python -m wotmap {start,locate,extract,inspect,build,serve}"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import config as config_mod
from .i18n import txt


def main(argv=None) -> int:
    # język potrzebny już do --help; błędy w config.toml zgłosi właściwe wczytanie niżej
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--config", type=Path)
    try:
        config_mod.load(pre.parse_known_args(argv)[0].config)
    except (OSError, ValueError):
        pass
    ap = argparse.ArgumentParser(prog="wotmap", description=txt("WoT position heatmaps for every tank class"))
    ap.add_argument("--config", type=Path, help=txt("path to config.toml"))
    ap.add_argument("--game-dir", type=Path, help=txt("game folder (the one with WorldOfTanks.exe)"))
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_start = sub.add_parser("start", 
                             help=txt("do everything: find the game, refresh data, start the server and the browser"))
    p_start.add_argument("--game-dir", type=Path, default=argparse.SUPPRESS, help=txt("game folder (the one with WorldOfTanks.exe)"))
    p_start.add_argument("--port", type=int)
    p_start.add_argument("--no-browser", action="store_true")
    p_start.add_argument("--pause", action="store_true", help=txt("wait for Enter after an error (menu shortcut)"))
    sub.add_parser("locate", help=txt("find the WoT installation (Wine/Lutris/Steam/Bottles)"))
    sub.add_parser("extract", help=txt("extract maps, minimaps and vehicle classes from the game files"))
    p_insp = sub.add_parser("inspect", help=txt("show a replay's header and packet types"))
    p_insp.add_argument("replay", type=Path)
    p_build = sub.add_parser("build", help=txt("build heatmaps from replays"))
    p_build.add_argument("dirs", nargs="*", type=Path,
                         help=txt("folders or .wotreplay files (default: archive + imports + replays_dirs)"))
    p_build.add_argument("--append", action="store_true", help=txt("add to the existing heatmaps"))
    p_build.add_argument("--check", action="store_true",
                         help=txt("only check whether the heatmaps have the current format (exit code 1 = rebuild)"))
    p_imp = sub.add_parser("import", help=txt("add other players' replays (files, folders, .zip)"))
    p_imp.add_argument("paths", nargs="+", type=Path)
    p_serve = sub.add_parser("serve", help=txt("start the map server"))
    p_serve.add_argument("--port", type=int)

    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")  # konsola Windows bez polskich znaków
    if args.cmd == "start":
        from .launcher import run
        return run(pause=args.pause, config=args.config, game_dir=args.game_dir, port=args.port,
                   browser=not args.no_browser)
    cfg = config_mod.load(args.config)
    if args.game_dir:
        cfg.game_dir = args.game_dir.expanduser()

    if args.cmd == "locate":
        found = config_mod.locate_game_dirs()
        if not found:
            print(txt("WorldOfTanks.exe not found. Set the path yourself in config.toml (game_dir)."))
            return 1
        for d in found:
            print(d)
        return 0

    if args.cmd == "extract":
        if not cfg.game_dir:
            print(txt("Set game_dir in config.toml or pass --game-dir"), file=sys.stderr)
            return 2
        from .gamefiles import extract_all
        extract_all(cfg.game_dir, cfg.data_dir)
        return 0

    if args.cmd == "inspect":
        from .replay import ReplayError, iter_positions, packet_histogram, read_header
        r = read_header(args.replay)
        print(txt("Map: {map} ({display})  player: {player}  team: {team}  vehicle: {vehicle}",
                  map=r.map_name, display=r.map_display_name, player=r.player_name,
                  team=r.player_team, vehicle=r.player_vehicle_type))
        print(txt("JSON blocks: {blocks}  vehicles in the header: {vehicles}",
                  blocks=len(r.blocks), vehicles=len(r.vehicles)))
        print(txt("Header keys:"), ", ".join(sorted(r.header)))
        try:
            hist = packet_histogram(r)
        except ReplayError as exc:
            print(txt("Packets: {error}", error=exc))
            return 1
        print(txt("Packet types (type: count):"))
        for ptype, n in hist.most_common(25):
            print(f"  {ptype:#06x}: {n}")
        pos = list(iter_positions(r, cfg.position_packet, cfg.position_offset))
        known = sum(1 for _, vid, *_ in pos if vid in r.vehicles)
        print(txt("Positions (type {type}, offset {offset}): {n}, with a known vehicle: {known}",
                  type=hex(cfg.position_packet), offset=cfg.position_offset, n=len(pos), known=known))
        for clock, vid, x, y, z in pos[:5]:
            print(f"  t={clock:7.2f} vid={vid} x={x:8.1f} y={y:6.1f} z={z:8.1f}")
        if pos and not known:
            print(txt("Positions found, but the vehicle IDs do not match: the offset is probably wrong."))
        return 0

    if args.cmd == "build":
        from .heatmap import all_replays, build, format_ok
        if args.check:
            return 0 if format_ok(cfg) else 1
        files = all_replays(cfg, args.dirs or None)
        if not files:
            print(txt("No replays (archive, imports and replays_dirs are empty)"), file=sys.stderr)
            return 2
        print(txt("Replays to process: {n}", n=len(files)))
        build(files, cfg, append=args.append, source="build")
        return 0

    if args.cmd == "import":
        from .importer import import_replays
        if not cfg.classes_file.exists():
            print(txt("No game data yet – run the program first (start or ./wot.sh)"), file=sys.stderr)
            return 2
        missing = [p for p in args.paths if not p.expanduser().exists()]
        if missing:
            print(txt("No such path: {paths}", paths=", ".join(map(str, missing))), file=sys.stderr)
            return 2
        res = import_replays(args.paths, cfg)
        return 0 if res["new"] or res["duplicates"] else 1

    if args.cmd == "serve":
        from .server import serve
        if args.port:
            cfg.port = args.port
        serve(cfg)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
