"""Język komunikatów programu (terminal, log serwera). Strona ma własny słownik: web/lang.js.

Kluczem jest tekst angielski: `txt("Game: {path}", path=...)`. Język ustawia `language`
w config.toml (domyślnie "en"). Nowy tekst trzeba dopisać do TEXTS, czego pilnuje test."""

from __future__ import annotations

LANGUAGES = ("en", "pl", "de")
DEFAULT = "en"

_current = DEFAULT


def use(language: str) -> None:
    global _current
    if language not in LANGUAGES:
        raise ValueError(f"language = {language!r}: use one of {', '.join(LANGUAGES)}")
    _current = language


def txt(text: str, **values) -> str:
    if _current != DEFAULT and text in TEXTS:
        text = TEXTS[text][LANGUAGES.index(_current) - 1]
    return text.format(**values) if values else text


# angielski: (polski, niemiecki)
TEXTS: dict[str, tuple[str, str]] = {
    # --- __main__ ---
    "WoT position heatmaps for every tank class": (
        "Heatmapy pozycji WoT dla każdej klasy czołgów",
        "WoT-Positions-Heatmaps für jede Panzerklasse"),
    "path to config.toml": ("ścieżka do config.toml", "Pfad zur config.toml"),
    "game folder (the one with WorldOfTanks.exe)": (
        "katalog gry (z WorldOfTanks.exe)", "Spielordner (der mit WorldOfTanks.exe)"),
    "do everything: find the game, refresh data, start the server and the browser": (
        "zrób wszystko: znajdź grę, odśwież dane, uruchom serwer i przeglądarkę",
        "alles auf einmal: Spiel finden, Daten aktualisieren, Server und Browser starten"),
    "wait for Enter after an error (menu shortcut)": (
        "po błędzie czekaj na Enter (skrót w menu)", "nach einem Fehler auf Enter warten (Menüverknüpfung)"),
    "find the WoT installation (Wine/Lutris/Steam/Bottles)": (
        "znajdź instalację WoT (Wine/Lutris/Steam/Bottles)", "WoT-Installation finden (Wine/Lutris/Steam/Bottles)"),
    "extract maps, minimaps and vehicle classes from the game files": (
        "wyciągnij mapy, minimapy i klasy pojazdów z plików gry",
        "Karten, Minikarten und Fahrzeugklassen aus den Spieldateien auslesen"),
    "show a replay's header and packet types": (
        "pokaż nagłówek i typy pakietów replaya", "Kopfdaten und Pakettypen eines Replays anzeigen"),
    "build heatmaps from replays": ("zbuduj heatmapy z replayów", "Heatmaps aus Replays erstellen"),
    "folders or .wotreplay files (default: archive + imports + replays_dirs)": (
        "katalogi lub pliki .wotreplay (domyślnie: archiwum + importy + replays_dirs)",
        "Ordner oder .wotreplay-Dateien (Standard: Archiv + Importe + replays_dirs)"),
    "add to the existing heatmaps": ("dołóż do istniejących heatmap", "zu den vorhandenen Heatmaps hinzufügen"),
    "only check whether the heatmaps have the current format (exit code 1 = rebuild)": (
        "tylko sprawdź, czy heatmapy mają aktualny format (kod wyjścia 1 = przebuduj)",
        "nur prüfen, ob die Heatmaps das aktuelle Format haben (Exit-Code 1 = neu erstellen)"),
    "add other players' replays (files, folders, .zip)": (
        "dodaj replaye innych graczy (pliki, foldery, .zip)",
        "Replays anderer Spieler hinzufügen (Dateien, Ordner, .zip)"),
    "start the map server": ("uruchom serwer z mapą", "Kartenserver starten"),
    "WorldOfTanks.exe not found. Set the path yourself in config.toml (game_dir).": (
        "Nie znaleziono WorldOfTanks.exe. Podaj ścieżkę ręcznie w config.toml (game_dir).",
        "WorldOfTanks.exe nicht gefunden. Trage den Pfad selbst in config.toml ein (game_dir)."),
    "Set game_dir in config.toml or pass --game-dir": (
        "Ustaw game_dir w config.toml albo podaj --game-dir",
        "Setze game_dir in config.toml oder gib --game-dir an"),
    "Map: {map} ({display})  player: {player}  team: {team}  vehicle: {vehicle}": (
        "Mapa: {map} ({display})  gracz: {player}  drużyna: {team}  pojazd: {vehicle}",
        "Karte: {map} ({display})  Spieler: {player}  Team: {team}  Fahrzeug: {vehicle}"),
    "JSON blocks: {blocks}  vehicles in the header: {vehicles}": (
        "Bloki JSON: {blocks}  pojazdów w nagłówku: {vehicles}",
        "JSON-Blöcke: {blocks}  Fahrzeuge in den Kopfdaten: {vehicles}"),
    "Header keys:": ("Klucze nagłówka:", "Schlüssel der Kopfdaten:"),
    "Packets: {error}": ("Pakiety: {error}", "Pakete: {error}"),
    "Packet types (type: count):": ("Typy pakietów (typ: liczba):", "Pakettypen (Typ: Anzahl):"),
    "Positions (type {type}, offset {offset}): {n}, with a known vehicle: {known}": (
        "Pozycje (typ {type}, offset {offset}): {n}, z rozpoznanym pojazdem: {known}",
        "Positionen (Typ {type}, Offset {offset}): {n}, mit bekanntem Fahrzeug: {known}"),
    "Positions found, but the vehicle IDs do not match: the offset is probably wrong.": (
        "Pozycje są, ale ID pojazdów nie pasują: offset jest pewnie zły.",
        "Positionen gefunden, aber die Fahrzeug-IDs passen nicht: Der Offset ist wohl falsch."),
    "No replays (archive, imports and replays_dirs are empty)": (
        "Brak replayów (archiwum, importy i replays_dirs są puste)",
        "Keine Replays (Archiv, Importe und replays_dirs sind leer)"),
    "Replays to process: {n}": ("Replayów do przetworzenia: {n}", "Zu verarbeitende Replays: {n}"),
    "No game data yet – run the program first (start or ./wot.sh)": (
        "Brak danych z gry – najpierw uruchom program (start albo ./wot.sh)",
        "Noch keine Spieldaten – starte zuerst das Programm (start oder ./wot.sh)"),
    "No such path: {paths}": ("Nie ma takiej ścieżki: {paths}", "Pfad existiert nicht: {paths}"),
    # --- config ---
    "{file}: unknown key '{key}'": ("{file}: nieznany klucz '{key}'", "{file}: unbekannter Schlüssel '{key}'"),
    # --- launcher ---
    "World of Tanks not found. Give the game folder: start --game-dir <folder>": (
        "Nie znaleziono World of Tanks. Podaj katalog gry: start --game-dir <katalog>",
        "World of Tanks nicht gefunden. Gib den Spielordner an: start --game-dir <Ordner>"),
    "World of Tanks not found. Enter the game folder (the one with WorldOfTanks.exe).": (
        "Nie znaleziono World of Tanks. Podaj katalog gry (ten z WorldOfTanks.exe).",
        "World of Tanks nicht gefunden. Gib den Spielordner ein (der mit WorldOfTanks.exe)."),
    "Game folder (empty = quit): ": ("Katalog gry (pusty = zakończ): ", "Spielordner (leer = beenden): "),
    "No game folder given.": ("Nie podano katalogu gry.", "Kein Spielordner angegeben."),
    "This does not look like the game folder (no res/packages): {path}": (
        "To nie wygląda na katalog gry (brak res/packages): {path}",
        "Das sieht nicht nach dem Spielordner aus (res/packages fehlt): {path}"),
    "Looking for World of Tanks…": ("Szukam World of Tanks…", "Suche World of Tanks…"),
    "This is not the game folder: {path}\nFix game_dir in {config}": (
        "To nie jest katalog gry: {path}\nPopraw game_dir w {config}",
        "Das ist nicht der Spielordner: {path}\nKorrigiere game_dir in {config}"),
    "Created {path}": ("Utworzono {path}", "{path} erstellt"),
    "Game: {path}": ("Gra: {path}", "Spiel: {path}"),
    "unknown version": ("nieznana wersja", "unbekannte Version"),
    "Extracting maps and vehicles from the game files ({version}). This takes a while…": (
        "Wyciągam mapy i pojazdy z plików gry ({version}). To potrwa…",
        "Lese Karten und Fahrzeuge aus den Spieldateien ({version}). Das dauert etwas…"),
    "Building heatmaps…": ("Buduję heatmapy…", "Erstelle Heatmaps…"),
    "Already running: {url}": ("Program już działa: {url}", "Läuft bereits: {url}"),
    "To quit, close this window or press Ctrl+C.": (
        "Aby zakończyć, zamknij to okno albo naciśnij Ctrl+C.",
        "Zum Beenden dieses Fenster schließen oder Strg+C drücken."),
    "Cannot start the server on port {port}: {error}\nTo use another port: --port or port in config.toml": (
        "Nie można uruchomić serwera na porcie {port}: {error}\nInny port: --port albo port w config.toml",
        "Server kann auf Port {port} nicht starten: {error}\nAnderer Port: --port oder port in config.toml"),
    "Error: {error}": ("Błąd: {error}", "Fehler: {error}"),
    "Press Enter to close this window…": (
        "Naciśnij Enter, aby zamknąć okno…", "Enter drücken, um das Fenster zu schließen…"),
    # --- importer ---
    "no map name": ("brak nazwy mapy", "kein Kartenname"),
    "different battle mode ({mode})": ("inny tryb bitwy ({mode})", "anderer Gefechtsmodus ({mode})"),
    "too few vehicles ({n})": ("za mało pojazdów ({n})", "zu wenige Fahrzeuge ({n})"),
    "unsupported packet format (game version {version})": (
        "nieobsługiwany format pakietów (wersja gry {version})",
        "nicht unterstütztes Paketformat (Spielversion {version})"),
    "  rejecting {name}: {reason}": ("  odrzucam {name}: {reason}", "  abgelehnt {name}: {reason}"),
    "New replays: {new}, already there: {dupes}, rejected: {rejected}": (
        "Nowe replaye: {new}, już były: {dupes}, odrzucone: {rejected}",
        "Neue Replays: {new}, bereits vorhanden: {dupes}, abgelehnt: {rejected}"),
    "The heatmaps have an old format – rebuilding everything…": (
        "Heatmapy mają stary format – przebudowuję wszystko…",
        "Die Heatmaps haben ein altes Format – alles wird neu erstellt…"),
    "Adding to the heatmaps…": ("Dokładam do heatmap…", "Füge zu den Heatmaps hinzu…"),
    # --- autoupdate ---
    "auto-update: no game data (start the program again)": (
        "auto-update: brak danych z gry (uruchom program od nowa)",
        "Auto-Update: keine Spieldaten (Programm neu starten)"),
    "auto-update: {message}": ("auto-update: {message}", "Auto-Update: {message}"),
    "auto-update: error: {error}": ("auto-update: błąd: {error}", "Auto-Update: Fehler: {error}"),
    "data reloaded (battles: {battles}, {source})": (
        "dane przeładowane (bitwy: {battles}, {source})", "Daten neu geladen (Gefechte: {battles}, {source})"),
    # --- heatmap ---
    "encounter battle": ("bitwa spotkaniowa", "Begegnungsgefecht"),
    "frontline": ("linia frontu", "Frontlinie"),
    "Onslaught 7 vs 7": ("Natarcie 7 na 7", "Ansturm 7 gegen 7"),
    "map training": ("trening map", "Kartentraining"),
    "assault": ("szturm", "Angriff"),
    "assault (variant 2)": ("szturm (wariant 2)", "Angriff (Variante 2)"),
    "data/vehicle_classes.json is missing – run `extract` first": (
        "brak data/vehicle_classes.json – najpierw uruchom `extract`",
        "data/vehicle_classes.json fehlt – führe zuerst `extract` aus"),
    "  skipping {name}: {reason}": ("  pomijam {name}: {reason}", "  überspringe {name}: {reason}"),
    "  WARNING: no meta for {name}, bounds guessed: {bounds}": (
        "  UWAGA: brak meta dla {name}, granice zgadnięte: {bounds}",
        "  ACHTUNG: keine Metadaten für {name}, Grenzen geschätzt: {bounds}"),
    "Replays used: {used}, broken: {skipped}, without positions: {no_pos}, maps: {maps}, "
    "hits with a shooter position: {hits} ({seconds} s)": (
        "Użyte replaye: {used}, błędne: {skipped}, bez pozycji: {no_pos}, mapy: {maps}, "
        "trafienia z pozycją strzelca: {hits} ({seconds} s)",
        "Verwendete Replays: {used}, fehlerhaft: {skipped}, ohne Positionen: {no_pos}, Karten: {maps}, "
        "Treffer mit Schützenposition: {hits} ({seconds} s)"),
    "Skipped, not the standard mode: {modes}": (
        "Pominięte, bo to nie tryb standardowy: {modes}", "Übersprungen, kein Standardmodus: {modes}"),
    "No replay had any positions: the packet format has probably changed.\n"
    "Run `python -m wotmap inspect <replay>` and set position_packet/position_offset in config.toml.": (
        "Żaden replay nie dał pozycji: format pakietów pewnie się zmienił.\n"
        "Uruchom `python -m wotmap inspect <replay>` i ustaw position_packet/position_offset w config.toml.",
        "Kein Replay enthielt Positionen: Das Paketformat hat sich wohl geändert.\n"
        "Führe `python -m wotmap inspect <replay>` aus und setze position_packet/position_offset in config.toml."),
    # --- gamefiles ---
    "folder {path} is missing – this does not look like the WoT folder": (
        "brak katalogu {path} – to nie wygląda na katalog WoT",
        "Ordner {path} fehlt – das sieht nicht nach dem WoT-Ordner aus"),
    "no boundingBox": ("brak boundingBox", "boundingBox fehlt"),
    "incomplete boundingBox": ("niepełny boundingBox", "boundingBox unvollständig"),
    "Vehicle parameters: {n} (with gun range: {ranged}, errors: {failed})": (
        "Parametry pojazdów: {n} (z zasięgiem działa: {ranged}, błędy: {failed})",
        "Fahrzeugdaten: {n} (mit Geschützreichweite: {ranged}, Fehler: {failed})"),
    "unknown height format": ("nieznany format wysokości", "unbekanntes Höhenformat"),
    "unexpected height PNG": ("nieoczekiwany PNG wysokości", "unerwartetes Höhen-PNG"),
    "space.bin: bad header": ("space.bin: zły nagłówek", "space.bin: fehlerhafter Dateikopf"),
    "space.bin: unknown layout of the BSMI/BSMO tables": (
        "space.bin: nieznany układ tablic BSMI/BSMO", "space.bin: unbekannter Aufbau der BSMI/BSMO-Tabellen"),
    "Indexed {n} files from {path}": ("Zindeksowano {n} plików z {path}", "{n} Dateien aus {path} indiziert"),
    "WARNING: list.xml not found – vehicle classes unknown": (
        "UWAGA: nie znaleziono list.xml – klasy pojazdów nieznane",
        "ACHTUNG: list.xml nicht gefunden – Fahrzeugklassen unbekannt"),
    "Vehicle classes: {classes}, identifiers: {ids}": (
        "Klasy pojazdów: {classes}, identyfikatory: {ids}", "Fahrzeugklassen: {classes}, Kennungen: {ids}"),
    "  {name}: buildings skipped ({error})": (
        "  {name}: budynki pominięte ({error})", "  {name}: Gebäude übersprungen ({error})"),
    "Maps: {ok}, with terrain: {terrains}": (
        "Mapy: {ok}, z ukształtowaniem terenu: {terrains}", "Karten: {ok}, mit Gelände: {terrains}"),
    # --- replay, packed_xml ---
    "{file}: file too short": ("{file}: plik za krótki", "{file}: Datei zu kurz"),
    "{file}: odd number of blocks ({n}), magic={magic}": (
        "{file}: dziwna liczba bloków ({n}), magic={magic}", "{file}: unplausible Blockanzahl ({n}), magic={magic}"),
    "{file}: block {i} is cut off": ("{file}: urwany blok {i}", "{file}: Block {i} ist abgeschnitten"),
    "{file}: block {i} is not JSON ({error})": (
        "{file}: blok {i} to nie JSON ({error})", "{file}: Block {i} ist kein JSON ({error})"),
    "{file}: no packet data (unfinished replay?)": (
        "{file}: brak danych pakietów (replay niezakończony?)", "{file}: keine Paketdaten (Replay unvollständig?)"),
    "{file}: cannot unpack the packets ({error})": (
        "{file}: nie udało się rozpakować pakietów ({error})", "{file}: Pakete lassen sich nicht entpacken ({error})"),
    "damaged packed XML: {error}": ("uszkodzony packed XML: {error}", "beschädigtes Packed XML: {error}"),
    "neither packed nor text XML: {error}": (
        "to nie jest ani packed, ani tekstowy XML: {error}", "weder Packed- noch Text-XML: {error}"),
    # --- server ---
    "off (set game_dir in config.toml)": (
        "wyłączone (ustaw game_dir w config.toml)", "aus (setze game_dir in config.toml)"),
    "Server: {url}\nBattle detection: {live}": (
        "Serwer: {url}\nWykrywanie bitwy: {live}", "Server: {url}\nGefechtserkennung: {live}"),
    "Heatmap auto-update after every battle: on": (
        "Auto-update heatmap po każdej bitwie: włączony", "Automatische Heatmap-Aktualisierung nach jedem Gefecht: an"),
}
