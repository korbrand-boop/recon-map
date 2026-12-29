# recon-map

**English** · [Polski](README.pl.md) · [Deutsch](README.de.md)

## 🧠 A World of Tanks map that learns by itself while you play

**You play. It remembers.** After every battle Recon Map adds it to what it knows: where tanks
survived, where they dealt damage from, which way the enemy went and where mistakes ended. In your next battle
on that map the hints are already one battle smarter. No clicking, and nothing is sent over the network.

**Every battle, won or lost, teaches your map.**

You see it in a browser, on your second monitor. It detects the current battle by itself (map, spawn
and your tank) and shows positions for your class: LT, MT, HT, TD or SPG.

💬 **Got a problem or an idea? Let's develop Recon Map together!** Write in
[GitHub Discussions](https://github.com/procrastinating-pro/recon-map/discussions): what does not work, what is missing
and what helps in your battles. For a problem, include your system, the program version and the error message.
Code contributions are welcome too.

### ⬇️ Download

| System | Installer | How to install |
|---|---|---|
| 🪟 **Windows** 10/11 (64-bit) | [Download `.exe`](https://github.com/procrastinating-pro/recon-map/releases/latest) | run `recon-map-…-setup.exe` |
| 🐧 **Linux**: Debian 12+, Ubuntu 24.04+ | [Download `.deb`](https://github.com/procrastinating-pro/recon-map/releases/latest) | `sudo apt install ./recon-map_*_all.deb` |

The links open the latest release; choose the file from the “Assets” list. Details: [Installers](#installers).

❤️ **Do you like Recon Map?** The program is free. If you want to support its development, you can
[sponsor procrastinating-pro on GitHub](https://github.com/sponsors/procrastinating-pro).

> **Unofficial fan tool.** The project is not affiliated with Wargaming.net, and is not supported
> or approved by it. “World of Tanks” and “Wargaming” are trademarks of Wargaming.net.
> The repository contains code and a few screenshots, but no game files. The program extracts minimaps, height maps and
> vehicle parameters locally from your game installation (`data/`, outside the repo). Do not distribute them,
> because they belong to Wargaming. Use at your own risk; the game rules are covered in
> [Compliance with the game rules](#compliance-with-the-game-rules).

## What you get as a player

The battle is loading and you wonder where to go? Recon Map recognises the map, your tank
and your spawn, and shows on the second monitor what worked on this map in earlier battles.

- **Where to go:** up to three best positions for your class.
- **Whether you get there in time:** your typical arrival time and the enemy's earliest typical time.
- **What to expect:** where enemies usually stand, where TDs fire from and where your class dies most.
- **Where to hide:** places covered from artillery and hull-down spots.
- **What to shoot at:** your tank against every opponent in the battle: penetration, number of shots, spotting, DPM.
- **Playing artillery?** The most common targets, and where a shell reaches or is blocked by a building or a hill.

You click nothing during the battle, and afterwards the program adds it to the data by itself.
**It does not show where enemies are now**, only where they usually were, like a map guide.

**At first the map is almost empty**, because it learns from your replays. You can fill it faster by
[importing other players' replays](#importing-other-players-replays). To start: [download the latest version](https://github.com/procrastinating-pro/recon-map/releases/latest)
and set replay recording to “All” in the game.

## What it looks like

![Tiger II on Prokhorovka: best positions, field of view, typical enemy positions, opening plan and line-ups](docs/img/en/battle-ht.jpg)

*Heavy tank: best positions P1–P3, typical enemy positions, opening plan and line-ups. Darkened inside the blue circle: what is not visible from P1.*

![Matchup matrix: penetration, number of shots, spotting and DPM against every opponent](docs/img/en/matchup-matrix.jpg)

*Matchup matrix: all shells of your tank and of every opponent.*

![Artillery on Karelia: commander view, targets, positions and places the shell does not reach](docs/img/en/artillery.jpg)

*Artillery: commander view with spots for allies D1, D2… for the first clash, a route for a wheeled LT, typical targets and places the shell does not reach (grey, diagonal stripes).*

<details>
<summary>More: the “Heatmap” style</summary>

![Prokhorovka in the Heatmap style](docs/img/en/heatmap.jpg)

*The same Prokhorovka in the “Heatmap” style.*

</details>

The maps and statistics are real, the battle and the line-ups are made up. The minimaps in the screenshots belong to Wargaming.net.

## How the statistics are calculated

Everything comes from replays: yours and the imported ones. The map is divided into a grid of 64 × 64 cells,
and the program stores what happened in each cell, separately for class, spawn and battle phase.

| What you see | How it is calculated |
|---|---|
| **Best positions (P1–P3)** | half and half: time spent in the place and damage dealt from it. Time of tanks that died counts only 25% |
| **Where enemies are** | how much time enemies spent there while spotted (◇ symbols and TD lines: only while standing still) |
| **Where your class dies** | places where tanks of your class from your spawn were destroyed |
| **Arrival time** | 20th percentile, so roughly every fifth tank was there this fast or faster |
| **“You get there first”** | your class is there at least 5 s before the earliest typical enemy within 100 m |
| **Cover from artillery, hull-down, field of view** | calculated from the terrain; cover and field of view also from buildings |
| **Matchup matrix** | tank parameters from the game files, in the top configuration |

**Tank tier:** the closer to your tier, the more something counts: same tier 100%, one away 50%,
two 25%, further 10%. For your class on your team the tank's own tier counts, for the rest the tiers of the whole battle.

**How much to trust it:** every layer shows **n**, the number of tanks in the data, and ⚠ means that it is too few.
It starts to make sense from about 30 battles per map. P1–P3 also show **how many battles** a position comes from:
“1 battle” is a single case, not a proven place.

**What the statistics do not say:**

- They are not win chances. Won and lost battles count the same.
- Enemies appear in a replay only once spotted, so a hidden TD or artillery may leave no trace.
- A common position is not always a good one, especially with little data.

## Layers

| Your class | Layers |
|---|---|
| **SPG** | most common targets (enemy standing still, weighted: HT/TD > MT > SPG > LT) · positions of artillery that survives and deals damage · where enemy artillery stands · where artillery dies |
| **LT / MT / HT / TD** | good positions for your class (survival + damage dealt) · where enemies usually are · enemy TD lines · enemy artillery fire zones · where your class dies most |

**Good positions** are half the time tanks spent there (those that died, with the weight `dead_weight`,
0.25 by default) and half the damage dealt from the place (`damage_share` in `config.toml` sets the proportion).
Damage and kills come from the hits recorded in the replay (`Vehicle.onHealthChanged`:
who, whom, how many HP). A shot counts at the shooter's position, a kill at the victim's.

Every layer shows **n**, how many vehicles of the class are in the data. Below n = 10
a ⚠ appears: the layer is only a rough guide. Importing other players' replays gives more data.

Every layer can be filtered by spawn and battle phase (0–2 min, 2–6 min, 6+ min, automatic by the clock).
Clicking the map draws the gun and view range circles. The A–K / 1–0 grid is the same as in the game.

### Which battles count

- **Standard mode only.** Encounter battles, assault, Onslaught (7 vs 7) and Frontline use
  other bases and spawns, so they are skipped; `build` and `import` say how many there were.
- **Weighting by tier** (a switch in the panel, on by default). A battle in which a tank of your tier
  could have played counts in full, one tier away half, two a quarter, further 10%.
  Tanks of **your class** on your team (good positions, deaths, arrival times) are weighted on the same
  scale, but by their **own** tier: for a tier VIII heavy a tier VIII counts in full, a tier VII half.
  Only the proportions matter, so the map does not vanish when all battles are from other tiers. The panel shows
  how many battles and tanks of your class are from your tier. **n** is still the true number of vehicles, and ⚠ takes the weights into account.

## Tactical markings

The default style uses, instead of blobs, **hatched areas with contours** (thin contour = 30%
intensity, thick = 65%), plus symbols in a simplified APP-6 style:

| Symbol | Meaning |
|---|---|
| blue rectangle **P1–P3** | best positions of your class (survival + damage) |
| red diamond | where the enemy class usually stands in this battle phase |
| icon in the frame | diagonal line = LT (reconnaissance), oval = MT, oval with a line = HT, Λ = TD, circle = artillery |
| blue arc **HD** | hull-down spot (from the terrain, only where your team drives) |
| red dashed **PL 1:00** | phase line: how far the enemy typically gets at the earliest in that time |
| green cross-hatching | terrain blocks the enemy artillery's shells (when you play artillery: only a green outline) |
| white × | deaths of your class |
| darkening inside the circle | what is not visible from the analysis point (terrain and buildings) |
| grey diagonal stripes with a white outline (artillery) | the shell does not get there from the analysis point, because terrain or a building blocks it |
| blue circle **YOU** | your live position (optional, can be turned off) |
| OBJ · BASE | bases: solid blue = yours, dashed red = the enemy's |

At first all layers and options are on; the browser remembers the ones you turn off.

On a wide screen everything fits without scrolling: the map in the middle, the plan and line-ups on the left (when playing artillery:
the plan and commander view, with the line-ups on the right), settings on the right. When space is short, the text in the panels gets smaller.

The “Heatmap” style in the panel brings back the old blobs.

## No clicking: analysis point, opening plan, line-ups

The field of view and the artillery trajectory are calculated by themselves. The analysis point is chosen in this order:
the clicked point (if you click; “Clear” goes back to automatic) → your live position (optional)
→ your spawn in the current battle → the best position (artillery: the P that covers the most targets,
other classes: P1). The panel shows “Calculated from: …”.

- **Opening plan**: for P1–P3 the number of battles the position comes from (your class stood there
  for at least 5 s or scored hits from there, in the chosen phase; 1 = a single case), the typical arrival time of your class and the earliest
  enemy arrival within 100 m (with the class), with the verdict “you get there first” or “the enemy may be first”
  (5 s margin). For artillery also **you hit N% of targets**: what share of typical enemy positions
  (the targets layer) a shell reaches from this position, with the trajectory calculated over terrain and buildings.
  Clicking a row moves the analysis point to that position.
- **Line-ups**: enemies and allies, grouped by class, with tiers. This is the same
  list the game shows on the loading screen (the arena list packet at the start of the recording).
  Verified on 1710 of 1710 vehicles from replays. The matchup matrix then shows exactly
  the opponents from the current battle. Cover from artillery uses the ballistics of the actual enemy
  artillery, and when there is none, the layer disappears and the panel says so.
- **My live position** (an option in the panel, can be turned off): from the recording of the current battle only
  the position of **your own** vehicle is read, which you see in the game anyway. It gives
  no hidden knowledge; the program does not store other vehicles' positions. The server provides it
  only when the page with the option turned on asks for it.

## Commander view (artillery)

Playing artillery you have time to look around. The “Commander view” panel and the turquoise symbols **D1, D2…** show
where allies of each type are worth having, so that you can support them **in the first clash**. Whatever
phase you choose, it uses the first 2 minutes and only your half of the map: cells to which your team has a shorter drive
than the enemy (when the map has battles from one spawn only: shorter in a straight line), with typical targets within 500 m. During a battle the types come
from the tank list on the loading screen; without a battle you see typical kinds. Clicking a row highlights the spot.

- **MT, HT, TD**: replays choose the spots (good positions of the class, without the spawn cells), and the terrain
  describes them: open line of fire, cover on the sides (a building or a slope), hull-down, cover from enemy artillery.
  The role from the game files shifts the choice: snipers towards open places, assault tanks towards covered ones.
- **LT by scouting, not damage.** A tracked one gets a post from which most typical
  enemy positions are visible (no closer than 150 m), a wheeled one a route from the spawn to the point where it should turn back.
  The route runs over cells that someone drove through in the replays.
- **You support N% of nearby targets**: what share of the typical targets 50–400 m from this spot your
  shell reaches. Calculated from the clicked point or your position, and while you are at the spawn, from the best position P.

Limitations:

- **It is a hint, not a ranking.** Over 114 battles terrain alone did not predict where a tank would do well,
  and spots from other battles on the same map did so only weakly. The role says how such tanks usually play; we have not
  checked whether matching the role to the place improves the result.
- Most spots currently come from a single battle (yellow “from 1 battle”).
- Bushes are not in the data: it is known where an LT will see the enemy from, but not where it can hide.
- The view does not know where allies are now and does not track them (see “Compliance with the game rules”).

## Arrival times (phase lines)

For every map cell: when vehicles first reach it, counted from the start
of the battle, in 10 s steps. The time shown is the 20th percentile, so “typically the earliest”
and not a single record. Gaps in the data of up to 10 s are filled with a straight line. Only
the recorder's team counts, because allies are always visible in a replay, and enemies only once spotted.
Enemy times therefore come from replays recorded from the opposite spawn. This is where importing helps.
Under the cursor you see times per class, e.g. “enemy at the earliest: LT 0:25 · MT 0:40 · HT 1:20”.

## Matchup matrix

The **Matchup matrix** button in the top bar replaces the map with a comparison of the chosen vehicle with the most common opponents from your replays
(±2 tiers). You can add opponents yourself. Every shell has its own table: the first has the standard
shell of you and your opponent, the second the second one, the third the third one (usually HE). Columns:

- **You → them**: your penetration at the chosen distance against the nominal armour of the hull
  (front, side, rear) and turret. Colours: green ≥ 1.8×, yellow 1.1–1.8× (depends on the angle),
  red < 1.1×. **OVM** means overmatch (calibre > 3× plate thickness).
- **Them → you**: the same for their shell against your armour.
- **Shots**: how many penetrating hits are needed to destroy the tank.
- **Spotting**: from what distance you see them and they see you, both stationary:
  `range − (range − 50) · camouflage`, without bushes.
- **DPM**: damage per minute with the shell, assuming penetration (HE deals far less without it).
  Colour: compared with the other side's standard shell.

The map panels are hidden in this view. Set the vehicle and the view bonus in the map view.

The default distance is the median distance from which your class scored hits on this map (from replays).
The armour is **nominal, without slope**: in practice, especially at the front, it is often much thicker.
Penetration drops linearly between 100 and 500 m (`piercingPower` from the game files).

## Terrain analysis

`extract` stores a height map of every map (`data/maps/<map>/terrain.npz`, a grid step of 1.56
or 3.125 m, from the `spaces/<map>/*.cdata_processed` tiles).

- **Field of view**: from the analysis point, darkens what is not visible from the height of the gun
  (2.3 m) within view range.
- **Artillery: where the shell reaches**: the low trajectory from the analysis point to every place,
  with the shell speed, gravity and maximum gun elevation from the game files (the chosen artillery or
  the typical one of the tier) and with the height difference. Grey diagonal stripes mean that terrain
  or a building blocks the trajectory, darkening means that the target is out of range. Under the cursor you see
  “flight ~3.2 s” or “terrain or a building blocks the shell – no hit”. At short range the trajectory is very
  flat (over 150 m it rises a few metres), so in cities houses block a lot.
- **Cover from artillery**: for the positions where enemy artillery usually stands, the low trajectory
  of a typical artillery shell of your tier is calculated to every cell. If terrain crosses it, the cell
  is covered. Shown only where your team goes.
- **Hull-down**: a ridge 0.8–2.1 m above the ground 4–16 m in front of the vehicle, in the direction from which
  the enemy usually comes (±20°), with a clear view from turret height 30–300 m further.

**Buildings** (since data version 3): `extract` reads static objects from `spaces/<map>/space.bin`
(sections BSMI: instance matrices, BSMO: bounding boxes and model names). It takes buildings, walls,
wagons and wrecks from 2 m in height, as boxes from the model's bounding box, stored in `terrain.npz`
as the height of the top (`obj_dm`, a grid of about 1 m). They are used by the field of view, the artillery trajectory, cover from
artillery and the view over the ridge for hull-down (the HD ridge itself is terrain only). Limitations:

- a bounding box can be larger than the walls (e.g. an L-shaped house), so in dense cities the field of view is too small.
  On Ensk and Berlin the program considers only 33–39% of the hits from replays possible, on open maps about 75%;
- roofs, hall interiors and some ruins are left out, because tanks drive under and through them;
- when a position P falls inside a building, the view is calculated from the nearest free place (up to 30 m);
- obstacles 10 m around the shooter and 4 m around the target are ignored (a tank does not stand in a building);
- **there are no rocks, trees or bushes**: hills are in the height map, and a box around
  a rock would block much more than in the game. Destructible houses count as intact.

## Ranges from the game files

`extract` stores in `data/vehicle_specs.json` the parameters of every vehicle in its top configuration,
that is the last turret and the gun of the highest tier. It stores the name, tier, view range
(`circularVisionRadius`), gun range and speed of the standard shell.

- **The vehicle** sets itself once a battle is detected. You can also type it in the panel, and the choice
  is remembered. The vehicle sets the class and both range circles.
- **Gun range** = `min(maxDistance, v²·sin(2θ)/g)`, where θ is the maximum gun elevation (≤ 45°).
  For tanks this gives `maxDistance` (720 m), for artillery the ballistic range, e.g. G.W. Panther 1299 m.
- **View**: the base value plus the chosen bonus (crew, optics), capped at 445 m as in the game.
- **Artillery**: after you click your position, targets out of gun range are dimmed.
  The hint under the cursor shows the distance and approximate flight time of the shell, or
  “out of range”. The flight time is calculated for flat terrain, on the low trajectory.

## Live battle detection

It needs no collected data. All sources are files the game writes itself:

| What | From | When |
|---|---|---|
| map | `game.log`: `[SPACE] Loading space: spaces/<map>` | loading screen |
| your tank → class | `game.log`: `Tips context for battle: ... compactDescr = N` + `data/vehicle_ids.json` | ~2 s later |
| your team | the starting position of your vehicle (`Avatar.set_playerVehicleID` in the log) in `replays/temp.wotreplay` vs. the bases in `meta.json` | start of the countdown |
| both line-ups | `replays/temp.wotreplay`: the arena vehicle list (nickname, tank, team), as on the loading screen | start of the countdown |
| your position (optional) | `replays/temp.wotreplay`: position packets of **your vehicle only**, read incrementally | continuously |
| return to the garage | `game.log`: loading of the garage space (`h41_…`) | immediately |

During a battle `temp.wotreplay` is a raw packet stream without a JSON header (the game adds the header
and encryption after the battle). Detecting the team therefore needs replay recording to be on.
On maps without bases (e.g. assault, special modes) you have to choose the spawn yourself.

## Compliance with the game rules

The program does **not** read the game's memory, does **not** modify the client and shows **nothing**
about the current battle beyond what you see in the game anyway: the map, your team, your tank, the line-ups
of both teams (loading screen, team panels) and optionally your own position (minimap).
It never reads other players' positions from the recording of the current battle. The heatmaps are statistics from
earlier battles, the same knowledge as in map guides.
Do not turn this into an in-game overlay or add live tracking of enemies, because that
falls under prohibited mods.

## Language

The page, the program's messages and the installers are in English (default), Polish and German.

- **Page:** the language list in the top bar. The browser remembers your choice.
- **Terminal messages and the page's default language:** `language = "de"` in `config.toml` (`en`, `pl` or `de`), then restart.
- **The Windows installer** uses the system language, or English if it is none of these three.
- Map and tank names come from the replays and game files, so they are in the language of your client.

## Quick start

```bash
./wot.sh            # prepares everything, runs the server in the background and opens the browser
./wot.sh update     # after a game patch / from time to time: dependencies, code, maps, heatmaps
./wot.sh stop | restart | status | logs
./wot.sh import ~/Downloads/replays   # other players' replays (files, folders, .zip)
./wot.sh autostart on  # the server starts with the game and stops when it closes
```

On every start `./wot.sh` copies new replays from the game to `data/replays_archive/`
(without duplicates, so even with “last battle only” every battle is kept), rebuilds
the heatmaps if there is anything new, and runs `extract` again when the game version changes.

## Automatic update after a battle

A running server updates the data by itself: after you return to the garage (from `game.log`, and additionally every minute)
it copies the new replay to the archive, adds that one battle to the heatmap of its map (about 0.2 s)
and refreshes the page. “Heatmaps updated: +1 battle (map)” appears on the page for a moment.
No restart is needed. Log: `./wot.sh logs`.

`./wot.sh update` is still useful after a game patch (new maps and vehicles) or when you want to recalculate
everything from scratch (`--force`).

## Importing other players' replays

Your own battles are a few replays per map, while reliable heatmaps need dozens.
Download replays yourself (e.g. packs from wotreplays) and add them:

```bash
./wot.sh import ~/Downloads/replays        # a folder (subfolders too)
./wot.sh import pack.zip battle.wotreplay  # a .zip and single files
```

Every file is checked. Rejected are damaged files, replays with another packet format
(another game version), modes other than standard and small battles (fewer than 10 vehicles). Copies go to `data/replays_import/`
under a name made from the checksum, so the same replay never counts twice, even when it is
already in the archive of your battles. New battles are added to the heatmaps at once, and a running server
notices it and refreshes the page. No restart is needed.

An import collects everything in the file, including the positions of other players in other people's battles.
This is the same knowledge as in map guides. None of it concerns the battle you are playing now.

## Autostart with the game

```bash
./wot.sh autostart on               # or: on --no-browser
./wot.sh autostart status | off
journalctl --user -u wot-map-helper -f   # what it is doing
```

It installs a systemd user service (`~/.config/systemd/user/wot-map-helper.service`),
which checks every 5 s whether the `WorldOfTanks.exe` process is running, that is the client under Proton/Wine.
It works whether you start the game from Steam or from the launcher.

- **The game has started**: the data is updated (like `./wot.sh start`), the server starts
  and the page opens in the browser, but only if no tab is open already.
- **The game is closed**: after 30 s without the game process the server is stopped. This margin covers
  a client restart after a patch.

The service starts with your session. You can turn it off with `./wot.sh autostart off`.

## Installers

Ready files are in the [latest release](https://github.com/procrastinating-pro/recon-map/releases/latest):

| System | File | Installation |
|---|---|---|
| Debian 12+, Ubuntu 24.04+ | `recon-map_<version>_all.deb` | `sudo apt install ./recon-map_<version>_all.deb` |
| Windows 10/11 (64-bit) | `recon-map-<version>-setup.exe` | run it; needs neither administrator rights nor Python |

Then start **Recon Map** from the menu (on Debian also the `recon-map` command). The program finds the game,
extracts its data (the first time and after a patch this takes longer), adds new replays, starts the server
and opens the browser. If it does not find the game, it asks for the folder. Closing the window quits the program.

- Data and `config.toml`: `~/.local/share/recon-map/` or `%LOCALAPPDATA%\recon-map\`.
  Uninstalling does not remove them.
- Import: `recon-map import <files or folders>`, on Windows
  `%LOCALAPPDATA%\Programs\recon-map\recon-map.cmd import <files or folders>`.
- The Windows installer is not digitally signed, so SmartScreen may warn you:
  “More info” → “Run anyway”.
- Autostart with the game is currently only in `wot.sh`.

Building on Linux (output in `dist/`): `packaging/build_deb.sh` and `packaging/build_windows.sh`
(needs `nsis`, `curl`, `unzip`, `pip`, Pillow). Release: raise `version` in `pyproject.toml`
and push the tag `v<version>`; GitHub Actions builds, checks and publishes both files.

## Installing from source

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -e '.[dev]'
cp config.example.toml config.toml      # set game_dir
.venv/bin/python -m wotmap locate       # helps to find the game folder in Wine/Lutris/Steam
```

Steam (snap): the game folder is `~/snap/steam/common/.local/share/Steam/steamapps/common/World of Tanks/eu`
(the client sits in a subfolder of the region). Verified on client v.2.4.2.2.

In the game: **Settings → General**, set replay recording to **“All”** (with “Last battle” every replay overwrites the previous one). It is required for automatic detection and for collecting data.

## Usage

```bash
.venv/bin/python -m wotmap extract          # maps, minimaps, bases, vehicle classes from the game files
.venv/bin/python -m wotmap build            # from scratch: archive + imports + replays_dirs
.venv/bin/python -m wotmap import ~/downloaded_replays
.venv/bin/python -m wotmap serve            # http://127.0.0.1:8765
```

Preview without the game (the “Demo” map, random data, http://127.0.0.1:8766):

```bash
.venv/bin/python scripts/make_demo.py
.venv/bin/python -m wotmap --config data-demo/config.toml serve
```

The demo has its own folder `data-demo/`, so it does not touch your data in `data/`.

## When build sees no positions

The replay header is stable, but the packet format changes with patches. Run:

```bash
.venv/bin/python -m wotmap inspect path/to/battle.wotreplay
```

It shows the packet types and how many positions it found. If it is 0 or “the vehicle IDs do not match”, look for
a frequent packet type and set `position_packet` / `position_offset` in `config.toml`.

## Limitations

- Exact positions (packet 0x0A) are in the replay only for vehicles near the recorder
  or spotted, allies included. The layers therefore show “where someone is usually seen”.
- In the standard mode most maps have no spawn points in the game files, only bases.
- Quality depends on the number of battles per map and spawn. The counter is in the panel; it starts to make sense from ~30.
- The early phase is counted from the first movement of a vehicle (end of the countdown); the automatic phase in the UI
  assumes ~35 s from the loading screen to the start.
- Damage is visible only when the shooter was within the recorder's range. Hidden enemy artillery
  or a TD far away in the bushes have no position, so their shots do not reach the layer.
- Ranges are for the top configuration and the standard shell. Differences in terrain height are not
  included: artillery fires further downhill and shorter uphill.
- Line-ups and the live position need replay recording to be on (like the team from the spawn).

## Licence

Code: MIT (the `LICENSE` file). The licence does not cover game files, data extracted from them
or the minimaps visible in the screenshots.

## Structure

```
wotmap/replay.py      .wotreplay parser (JSON header + Blowfish/zlib + packets)
wotmap/packed_xml.py  decoder of BigWorld's binary XML
wotmap/gamefiles.py   extract from res/packages/*.pkg
wotmap/heatmap.py     aggregation: [kind, team, class, phase, row, column]
wotmap/battles.py     separate storage for every battle, weighted sums (battle and tank tier)
wotmap/compose.py     layers depending on the player's class
wotmap/command.py     commander view for artillery: spots for allies by type
wotmap/live.py        battle detection from game.log and temp.wotreplay
wotmap/autoupdate.py  adds battles after the return to the garage, reloads after an import
wotmap/importer.py    import of other players' replays
wotmap/server.py      HTTP (stdlib) + wotmap/web/ (frontend)
wotmap/launcher.py    `start` for the installer version (counterpart of wot.sh)
wotmap/oscompat.py    Linux/Windows differences
wotmap/i18n.py        language of the messages (the page has its own dictionary: wotmap/web/lang.js)
packaging/            building the .deb and the Windows installer
```
