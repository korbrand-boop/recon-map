"""`wotmap start`: wszystko, co potrzebne po zainstalowaniu z pakietu (.deb, instalator Windows).

Znajduje grę, wyciąga z niej dane (pierwszy raz i po każdym patchu), dokłada nowe replaye,
uruchamia serwer i otwiera przeglądarkę. W katalogu z kodem to samo robi wot.sh."""

from __future__ import annotations

import json
import re
import sys
import urllib.request
import webbrowser
from pathlib import Path

from . import config as config_mod
from .config import Config
from .i18n import txt

VERSION_RE = re.compile(r"<version>(.*?)</version>", re.S)


class StartError(Exception):
    """Błąd do pokazania użytkownikowi bez śladu stosu."""


def is_game_dir(path: Path | None) -> bool:
    return path is not None and (path / "res" / "packages").is_dir()


def _ask_game_dir() -> Path:
    if not sys.stdin or not sys.stdin.isatty():
        raise StartError(txt("World of Tanks not found. Give the game folder: start --game-dir <folder>"))
    print(txt("World of Tanks not found. Enter the game folder (the one with WorldOfTanks.exe)."))
    while True:
        text = input(txt("Game folder (empty = quit): ")).strip().strip('"')
        if not text:
            raise StartError(txt("No game folder given."))
        path = Path(text).expanduser()
        if is_game_dir(path):
            return path
        print(txt("This does not look like the game folder (no res/packages): {path}", path=path))


def ensure_config(path: Path | None = None, game_dir: Path | None = None) -> Config:
    """Wczytuje config.toml, a przy pierwszym uruchomieniu znajduje grę i go tworzy."""
    path = path or config_mod.CONFIG_FILE
    cfg = config_mod.load(path)
    if game_dir is not None:
        cfg.game_dir = game_dir.expanduser()
    if cfg.game_dir is None:
        print(txt("Looking for World of Tanks…"), flush=True)
        cfg.game_dir = next((d for d in config_mod.locate_game_dirs() if is_game_dir(d)), None) or _ask_game_dir()
    if not is_game_dir(cfg.game_dir):
        raise StartError(txt("This is not the game folder: {path}\nFix game_dir in {config}",
                             path=cfg.game_dir, config=path))
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        # napis JSON to poprawny napis TOML (ważne przy \ w ścieżkach Windows)
        path.write_text(f"game_dir = {json.dumps(str(cfg.game_dir), ensure_ascii=False)}\n", encoding="utf-8")
        print(txt("Created {path}", path=path))
    print(txt("Game: {path}", path=cfg.game_dir), flush=True)
    return cfg


def game_version(game_dir: Path) -> str:
    try:
        m = VERSION_RE.search((game_dir / "version.xml").read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return ""
    return " ".join(m.group(1).split()) if m else ""


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() if path.exists() else ""


def refresh(cfg: Config) -> None:
    """Dane z gry (gdy nieaktualne) + nowe replaye."""
    from .autoupdate import AutoUpdater
    from .gamefiles import EXTRACT_VERSION, extract_all
    from .heatmap import all_replays, build, format_ok

    version = game_version(cfg.game_dir)
    stamp = cfg.data_dir / ".game_version"
    fresh = (stamp.exists() and _read(stamp) == version and _read(cfg.extract_stamp) == str(EXTRACT_VERSION)
             and all(f.exists() for f in (cfg.classes_file, cfg.vehicle_ids_file, cfg.specs_file)))
    if not fresh:
        print(txt("Extracting maps and vehicles from the game files ({version}). This takes a while…",
                  version=version or txt("unknown version")), flush=True)
        extract_all(cfg.game_dir, cfg.data_dir)
    updater = AutoUpdater(cfg)
    if fresh and format_ok(cfg):
        updater.check()  # archiwizuje i dokłada tylko nowe bitwy
        return
    updater.archive_new()
    print(txt("Building heatmaps…"), flush=True)
    build(all_replays(cfg), cfg, source="build")
    stamp.write_text(version + "\n", encoding="utf-8")  # na końcu: przerwany start zacznie od nowa


def _running(port: int) -> bool:
    """Czy na tym porcie działa już nasz serwer."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/state", timeout=2) as r:
            return "data_version" in json.load(r)
    except (OSError, ValueError):
        return False


def start(config: Path | None = None, game_dir: Path | None = None, port: int | None = None,
          browser: bool = True) -> int:
    cfg = ensure_config(config, game_dir)
    if port:
        cfg.port = port
    url = f"http://127.0.0.1:{cfg.port}"

    def show():
        if browser:
            webbrowser.open(url)

    if _running(cfg.port):
        print(txt("Already running: {url}", url=url))
        show()
        return 0
    refresh(cfg)
    from .server import serve
    print(txt("To quit, close this window or press Ctrl+C."))
    try:
        serve(cfg, on_ready=show)
    except OSError as exc:
        raise StartError(txt("Cannot start the server on port {port}: {error}\n"
                             "To use another port: --port or port in config.toml", port=cfg.port, error=exc)) from exc
    return 0


def run(pause: bool = False, **kw) -> int:
    """start() z czytelnym błędem; `pause` zostawia okno otwarte (skrót w menu)."""
    try:
        return start(**kw)
    except KeyboardInterrupt:
        return 0
    except StartError as exc:
        print("\n" + txt("Error: {error}", error=exc), file=sys.stderr)
    except Exception:
        if not pause:
            raise
        import traceback
        traceback.print_exc()
    if pause and sys.stdin and sys.stdin.isatty():
        input("\n" + txt("Press Enter to close this window…"))
    return 1
