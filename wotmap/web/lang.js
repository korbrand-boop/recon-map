"use strict";
// Język strony. Kluczem jest tekst angielski (taki jak w index.html i w wywołaniach T()),
// wartością [polski, niemiecki]. Każdy wpis w osobnej linii, bo czyta je test w Pythonie.

const LANGS = { en: "English", pl: "Polski", de: "Deutsch" };
const TEXTS = {
  // --- index.html ---
  "WoT – tactical map": ["WoT – mapa taktyczna", "WoT – taktische Karte"],
  "Tactical map": ["Mapa taktyczna", "Taktische Karte"],
  "Battle detection: …": ["Wykrywanie bitwy: …", "Gefechtserkennung: …"],
  "Language": ["Język", "Sprache"],
  "View": ["Widok", "Ansicht"],
  "Map": ["Mapa", "Karte"],
  "Choose a vehicle to see the matrix": ["Wybierz pojazd, żeby zobaczyć macierz", "Wähle ein Fahrzeug, um die Matrix zu sehen"],
  "Matchup matrix": ["Macierz starć", "Duellmatrix"],
  "Phase": ["Faza", "Phase"],
  "Battles in data": ["Bitwy w danych", "Gefechte in Daten"],
  "Approximate time since the countdown ended": ["Czas od końca odliczania, w przybliżeniu", "Ungefähre Zeit seit dem Ende des Countdowns"],
  "Battle time": ["Czas bitwy", "Gefechtszeit"],
  "Minimap with heatmaps": ["Minimapa z heatmapami", "Minikarte mit Heatmaps"],
  "Distance": ["Dystans", "Entfernung"],
  "Add": ["Dodaj", "Hinzufügen"],
  "opponent…": ["przeciwnik…", "Gegner…"],
  "certain": ["pewne", "sicher"],
  "penetration ≥ 1.8× armour, or overmatch (OVM, calibre > 3× plate) ·": ["przebicie ≥ 1,8× pancerza albo przebicie kalibrem (OVM, kaliber > 3× płyta) ·", "Durchschlag ≥ 1,8× Panzerung oder Kaliberüberlegenheit (OVM, Kaliber > 3× Platte) ·"],
  "depends on the angle": ["zależy od kąta", "winkelabhängig"],
  "1.1–1.8× ·": ["1,1–1,8× ·", "1,1–1,8× ·"],
  "no": ["nie", "nein"],
  "< 1.1×. Nominal armour (without slope), so in practice it is often thicker. Penetration drops linearly from 100 to 500 m. Shots and DPM assume penetration; HE deals far less without it. Spotting is calculated for stationary tanks, without bushes, with the view bonus set in the map view.": ["< 1,1×. Pancerz nominalny (bez nachylenia), więc realnie bywa grubszy. Przebicie spada liniowo między 100 a 500 m. Strzały i DPM zakładają przebicie; HE bez przebicia zadaje dużo mniej. Wykrywanie liczone na postoju, bez krzaków, z bonusem do widzenia ustawionym w widoku mapy.", "< 1,1×. Nominale Panzerung (ohne Neigung), in der Praxis ist sie oft dicker. Der Durchschlag sinkt linear von 100 bis 500 m. Schüsse und DPM setzen Durchschlag voraus; HE richtet ohne ihn viel weniger Schaden an. Aufklärung gilt für stehende Panzer, ohne Büsche, mit dem in der Kartenansicht gewählten Sichtbonus."],
  "Follow the battle (auto)": ["Podążaj za bitwą (auto)", "Gefecht folgen (automatisch)"],
  "Reads only your own vehicle's position (nobody else's) from the recording of the current battle.": ["Czyta z nagrania trwającej bitwy wyłącznie pozycję Twojego pojazdu (nikogo innego).", "Liest aus der Aufzeichnung des laufenden Gefechts nur die Position deines eigenen Fahrzeugs (von niemandem sonst)."],
  "My live position": ["Moja pozycja na żywo", "Meine Live-Position"],
  "Vehicle": ["Pojazd", "Fahrzeug"],
  "e.g. Tiger I": ["np. Tiger I", "z. B. Tiger I"],
  "Your class": ["Twoja klasa", "Deine Klasse"],
  "Your spawn": ["Twój spawn", "Dein Spawn"],
  "Team 1": ["Drużyna 1", "Team 1"],
  "Team 2": ["Drużyna 2", "Team 2"],
  "Battle phase": ["Faza bitwy", "Gefechtsphase"],
  "Auto (clock)": ["Auto (zegar)", "Auto (Uhr)"],
  "Early (0–2 min)": ["Początek (0–2 min)", "Anfang (0–2 min)"],
  "Mid (2–6 min)": ["Środek (2–6 min)", "Mitte (2–6 min)"],
  "Late (6+ min)": ["Koniec (6+ min)", "Ende (6+ min)"],
  "Whole battle": ["Cała bitwa", "Ganzes Gefecht"],
  "Layers": ["Warstwy", "Ebenen"],
  "Markings": ["Znaki", "Stil"],
  "Tactical": ["Taktyczne", "Taktisch"],
  "Heatmap": ["Heatmapa", "Heatmap"],
  "Tanks of your class count more the closer they are to your tier: same tier in full, one tier away half, two a quarter, further 10%. Enemies and other classes: the same, but by the tiers of the whole battle.": ["Czołgi Twojej klasy liczą się tym mocniej, im bliżej są Twojego poziomu: ten sam w pełni, o poziom dalej połowa, o dwa ćwierć, dalej 10%. Wrogowie i pozostałe klasy: tak samo, ale według poziomów całej bitwy.", "Panzer deiner Klasse zählen umso mehr, je näher sie deiner Stufe sind: gleiche Stufe voll, eine Stufe entfernt halb, zwei ein Viertel, weiter 10 %. Gegner und andere Klassen: genauso, aber nach den Stufen des ganzen Gefechts."],
  "Weight by tier": ["Ważenie po poziomie", "Nach Stufe gewichten"],
  "Symbols: enemy ◇, you ▭, HD": ["Znaki: wróg ◇, Ty ▭, HD", "Symbole: Gegner ◇, du ▭, HD"],
  "Artillery only: where allies of each type are worth having. The spots come from finished battles and terrain, not from ally positions in the current battle.": ["Tylko dla arty: gdzie warto widzieć sojuszników danego typu. Miejsca pochodzą z zakończonych bitew i terenu, nie z pozycji sojuszników w trwającej bitwie.", "Nur für Artillerie: wo Verbündete des jeweiligen Typs nützlich sind. Die Stellen stammen aus beendeten Gefechten und dem Gelände, nicht aus Positionen der Verbündeten im laufenden Gefecht."],
  "Commander view (artillery)": ["Widok dowódcy (arta)", "Kommandantenansicht (Arty)"],
  "When the enemy reaches a place at the earliest": ["Kiedy wróg najwcześniej dociera w dane miejsce", "Wann der Gegner einen Ort frühestens erreicht"],
  "Enemy phase lines": ["Linie fazowe wroga", "Phasenlinien Gegner"],
  "Your phase lines": ["Linie fazowe Twoje", "Phasenlinien eigene"],
  "Darkened = not visible from the analysis point. For artillery: grey stripes with an outline = the shell does not reach. Calculated automatically.": ["Przyciemnione = tego nie widać z punktu analizy. Dla arty: szare pasy z obrysem = pocisk nie doleci. Liczone automatycznie.", "Abgedunkelt = vom Analysepunkt aus nicht sichtbar. Für Artillerie: graue Streifen mit Umriss = die Granate kommt nicht an. Wird automatisch berechnet."],
  "Field of view / fire": ["Pole widzenia / ostrzału", "Sicht- / Schussfeld"],
  "Range circles": ["Okręgi zasięgu", "Reichweitenkreise"],
  "Gun [m]": ["Działo [m]", "Geschütz [m]"],
  "View [m]": ["Widzenie [m]", "Sicht [m]"],
  "Crew (e.g. 100% + Brothers in Arms), optics/binoculars. The game caps spotting at 445 m anyway.": ["Załoga (np. 100% + Braterstwo), optyka/lornetka. Gra i tak ucina widzenie na 445 m.", "Besatzung (z. B. 100 % + Waffenbrüder), Optik/Scherenfernrohr. Das Spiel begrenzt die Aufklärung ohnehin auf 445 m."],
  "View bonus": ["Bonus do widzenia", "Sichtbonus"],
  "no bonuses": ["bez bonusów", "ohne Bonus"],
  "+10% (crew)": ["+10% (załoga)", "+10 % (Besatzung)"],
  "+20% (+ optics)": ["+20% (+ optyka)", "+20 % (+ Optik)"],
  "+30% (max)": ["+30% (maks.)", "+30 % (max.)"],
  "Click the map to calculate from another point.": ["Kliknij mapę, żeby liczyć z innego punktu.", "Klicke auf die Karte, um von einem anderen Punkt aus zu rechnen."],
  "Returns to the automatic point": ["Wraca do liczenia automatycznego", "Zurück zum automatischen Punkt"],
  "Clear": ["Wyczyść", "Zurücksetzen"],
  // --- klasy i warstwy (nazwy z serwera: classes.py, compose.py) ---
  "Light tank (LT)": ["Lekki (LT)", "Leichter Panzer (LT)"],
  "Medium tank (MT)": ["Średni (MT)", "Mittlerer Panzer (MT)"],
  "Heavy tank (HT)": ["Ciężki (HT)", "Schwerer Panzer (HT)"],
  "Tank destroyer (TD)": ["Niszczyciel czołgów (TD)", "Jagdpanzer (TD)"],
  "Artillery (SPG)": ["Artyleria (SPG)", "Artillerie (SPG)"],
  "Most common targets (enemy standing still)": ["Najczęstsze cele (wróg stoi w miejscu)", "Häufigste Ziele (Gegner steht still)"],
  "Artillery positions: survives and deals damage": ["Pozycje arty: przeżywa i zadaje obrażenia", "Artilleriepositionen: überlebt und macht Schaden"],
  "Where enemy artillery stands (counter-battery)": ["Gdzie stoi wroga arta (kontr-arta)", "Wo gegnerische Artillerie steht (Konterfeuer)"],
  "Where artillery dies": ["Gdzie ginie arta", "Wo Artillerie zerstört wird"],
  "Good positions: survival + damage dealt": ["Dobre pozycje: przeżywalność + zadane obrażenia", "Gute Positionen: Überleben + verursachter Schaden"],
  "Where enemies usually are": ["Gdzie zwykle są wrogowie", "Wo Gegner meist sind"],
  "Enemy TD firing lines": ["Linie strzału wrogich TD", "Schusslinien gegnerischer TDs"],
  "Enemy artillery fire zones (where your team stands)": ["Strefy ostrzału wrogiej arty (gdzie stoi Twoja drużyna)", "Feuerzonen gegnerischer Artillerie (wo dein Team steht)"],
  "Where your class dies most": ["Gdzie najczęściej ginie Twoja klasa", "Wo deine Klasse am häufigsten zerstört wird"],
  "Terrain cover from enemy artillery": ["Osłona terenu przed wrogą artą", "Geländedeckung vor gegnerischer Artillerie"],
  // --- app.js, tactical.js ---
  "no data": ["brak danych", "keine Daten"],
  "no maps: run extract/build": ["brak map: uruchom extract/build", "keine Karten: extract/build ausführen"],
  "In battle: {map} · {who} · team {team}": ["W bitwie: {map} · {who} · drużyna {team}", "Im Gefecht: {map} · {who} · Team {team}"],
  "In battle: {map} · {who} · choose your spawn": ["W bitwie: {map} · {who} · wybierz swój spawn", "Im Gefecht: {map} · {who} · wähle deinen Spawn"],
  "In the garage – waiting for a battle": ["W garażu – czekam na bitwę", "In der Garage – warte auf ein Gefecht"],
  "Detection error: {error}": ["Błąd wykrywania: {error}", "Erkennungsfehler: {error}"],
  "no connection": ["brak połączenia", "keine Verbindung"],
  "Battle detection is off (set game_dir)": ["Wykrywanie bitwy wyłączone (ustaw game_dir)", "Gefechtserkennung ist aus (game_dir setzen)"],
  "range {n} m": ["zasięg {n} m", "Reichweite {n} m"],
  "view {n} m base": ["widzenie {n} m bazowo", "Sicht {n} m Grundwert"],
  "shell {n} m/s": ["pocisk {n} m/s", "Granate {n} m/s"],
  "Maps and vehicles updated from the game files": ["Zaktualizowano mapy i pojazdy z plików gry", "Karten und Fahrzeuge aus den Spieldateien aktualisiert"],
  "Heatmaps updated from an import: +{n}": ["Heatmapy zaktualizowane z importu: +{n}", "Heatmaps durch Import aktualisiert: +{n}"],
  "Heatmaps updated: +{n}": ["Heatmapy zaktualizowane: +{n}", "Heatmaps aktualisiert: +{n}"],
  "No heatmaps for this map. Build them:": ["Brak heatmap dla tej mapy. Zbuduj je:", "Keine Heatmaps für diese Karte. So erstellst du sie:"],
  "{n} deaths": ["{n} zgon.", "{n} Zerstörungen"],
  "Vehicles in the data: {n}": ["Pojazdów w danych: {n}", "Fahrzeuge in den Daten: {n}"],
  ", total time: {time}": [", łączny czas: {time}", ", Gesamtzeit: {time}"],
  ", damage dealt: {n} HP": [", zadane obrażenia: {n} HP", ", verursachter Schaden: {n} HP"],
  ". Too little data – treat it as a rough guide.": [". Za mało danych – traktuj orientacyjnie.", ". Zu wenige Daten – nur als grobe Orientierung."],
  "Data: {a} from spawn 1, {b} from spawn 2.": ["Dane: {a} ze spawnu 1, {b} ze spawnu 2.", "Daten: {a} von Spawn 1, {b} von Spawn 2."],
  "Phase: {phase}.": ["Faza: {phase}.", "Phase: {phase}."],
  "⚠ = little data, add replays.": ["⚠ = mało danych, dodaj replaye.", "⚠ = wenige Daten, füge Replays hinzu."],
  "n = how many vehicles of the class are in the data. ⚠ = below 10 (after weighting): not reliable, add replays: ./wot.sh import <folder>. Enemies appear in replays only once spotted.": ["n = ile pojazdów danej klasy jest w danych. ⚠ = poniżej 10 (po zważeniu): mało wiarygodne, dodaj replaye: ./wot.sh import <folder>. Wrogów widać w replayach tylko po wykryciu.", "n = wie viele Fahrzeuge der Klasse in den Daten sind. ⚠ = unter 10 (nach Gewichtung): wenig verlässlich, füge Replays hinzu: ./wot.sh import <Ordner>. Gegner erscheinen in Replays erst, wenn sie aufgeklärt sind."],
  "{cls} tanks of tier {tier}: {same} of {all}": ["Czołgi {cls} z poziomu {tier}: {same} z {all}", "{cls}-Panzer der Stufe {tier}: {same} von {all}"],
  ", the rest count less": [", pozostałe liczą się słabiej", ", die übrigen zählen weniger"],
  "All from your tier ({tier}).": ["Wszystkie z Twojego poziomu ({tier}).", "Alle von deiner Stufe ({tier})."],
  "Battles from your tier ({tier}): {n}, the rest count less.": ["Bitwy z Twojego poziomu ({tier}): {n}, pozostałe liczą się słabiej.", "Gefechte deiner Stufe ({tier}): {n}, die übrigen zählen weniger."],
  "None are from your tier ({tier}), treat it as a rough guide.": ["Żadna nie jest z Twojego poziomu ({tier}), traktuj orientacyjnie.", "Keines ist von deiner Stufe ({tier}), nur als grobe Orientierung."],
  "early": ["początek", "Anfang"],
  "mid": ["środek", "Mitte"],
  "late": ["koniec", "Ende"],
  "whole battle": ["cała bitwa", "ganzes Gefecht"],
  "PL": ["LF", "PL"],
  "OBJ · YOUR BASE": ["OBJ · TWOJA BAZA", "OBJ · DEINE BASIS"],
  "OBJ · ENEMY BASE": ["OBJ · BAZA WROGA", "OBJ · GEGNERBASIS"],
  "YOU": ["TY", "DU"],
  "the clicked point": ["kliknięty punkt", "angeklickter Punkt"],
  "your position (live)": ["Twoja pozycja (na żywo)", "deine Position (live)"],
  "your spawn": ["Twój spawn", "dein Spawn"],
  "{label} – most targets in range": ["{label} – najwięcej celów w zasięgu", "{label} – die meisten Ziele in Reichweite"],
  "P1 – best position for your class": ["P1 – najlepsza pozycja Twojej klasy", "P1 – beste Position deiner Klasse"],
  "Calculated from: {label}": ["Liczone z: {label}", "Berechnet von: {label}"],
  "Clear = automatic": ["Wyczyść = automatycznie", "Zurücksetzen = automatisch"],
  "terrain or a building blocks the shell – no hit": ["tor zasłania teren lub budynek – nie doleci", "Gelände oder Gebäude blockiert die Granate – kein Treffer"],
  "out of range": ["poza zasięgiem", "außer Reichweite"],
  "flight ~{n} s": ["lot ~{n} s", "Flugzeit ~{n} s"],
  "arrival ~{time}": ["dojazd ~{time}", "Ankunft ~{time}"],
  "enemy {cls} at the earliest ~{time}": ["wróg {cls} najwcześniej ~{time}", "Gegner {cls} frühestens ~{time}"],
  "you get there first": ["zdążysz", "du bist zuerst da"],
  "the enemy may be first": ["wróg może być pierwszy", "der Gegner kann zuerst da sein"],
  "you hit {n}% of targets": ["trafisz {n}% celów", "du triffst {n} % der Ziele"],
  "too little timing data": ["za mało danych o czasach", "zu wenige Zeitdaten"],
  "In how many battles your class stood here or fired from here (in the chosen phase)": ["W tylu bitwach Twoja klasa stała tu albo stąd strzelała (w wybranej fazie)", "In so vielen Gefechten stand deine Klasse hier oder schoss von hier (in der gewählten Phase)"],
  "Click to calculate from this position": ["Kliknij, by liczyć z tej pozycji", "Klicken, um von dieser Position aus zu rechnen"],
  "No enemy artillery in this battle – no cover from it needed.": ["W tej bitwie nie ma wrogiej arty – osłona przed nią niepotrzebna.", "Keine gegnerische Artillerie in diesem Gefecht – Deckung davor ist unnötig."],
  "% of targets: typical enemy positions the shell reaches (trajectory over terrain and buildings).": ["% celów: typowe pozycje wroga, do których pocisk doleci (tor lotu nad terenem i budynkami).", "% der Ziele: typische Gegnerpositionen, die die Granate erreicht (Flugbahn über Gelände und Gebäude)."],
  "Opening plan": ["Plan na start", "Startplan"],
  "Line-ups": ["Skład bitwy", "Aufstellungen"],
  "Team not known yet (waiting for the spawn).": ["Drużyna jeszcze nieznana (czekam na spawn).", "Team noch unbekannt (warte auf den Spawn)."],
  "Enemies ({n}) · artillery: {spg}": ["Wrogowie ({n}) · arta: {spg}", "Gegner ({n}) · Arty: {spg}"],
  "none": ["brak", "keine"],
  "Allies ({n})": ["Sojusznicy ({n})", "Verbündete ({n})"],
  "Error: {error}": ["Błąd: {error}", "Fehler: {error}"],
  "enemy at the earliest: {times}": ["wróg najwcześniej: {times}", "Gegner frühestens: {times}"],
  // --- matrix.js ---
  "calibre {n} mm": ["kaliber {n} mm", "Kaliber {n} mm"],
  "damage {n}": ["obrażenia {n}", "Schaden {n}"],
  "penetration {pen} mm, armour {armor} mm": ["przebicie {pen} mm, pancerz {armor} mm", "Durchschlag {pen} mm, Panzerung {armor} mm"],
  ", overmatch": [", przebicie kalibrem", ", Kaliberüberlegenheit"],
  "opponents from the current battle": ["przeciwnicy z bieżącej bitwy", "Gegner aus dem laufenden Gefecht"],
  "typical hit distance of your class on this map:": ["typowy dystans trafień Twojej klasy na tej mapie:", "typische Trefferentfernung deiner Klasse auf dieser Karte:"],
  "remove": ["usuń", "entfernen"],
  "in battle {n}×": ["w bitwie {n}×", "im Gefecht {n}×"],
  "You spot them / they spot you (stationary, no bushes)": ["Ty wykrywasz jego / on wykrywa Ciebie (na postoju, bez krzaków)", "Du siehst ihn / er sieht dich (stehend, ohne Büsche)"],
  "Shell {n}:": ["Pocisk {n}:", "Granate {n}:"],
  "You → them": ["Ty → on", "Du → er"],
  "Them → you": ["On → Ty", "Er → du"],
  "Opponent": ["Przeciwnik", "Gegner"],
  "hull F": ["kadłub P", "Wanne V"],
  "turret F": ["wieża P", "Turm V"],
  "side": ["bok", "Seite"],
  "rear": ["tył", "Heck"],
  "hits needed to destroy": ["trafień, by zniszczyć", "Treffer bis zur Zerstörung"],
  "shots": ["strzały", "Schüsse"],
  "damage per minute": ["obrażenia na minutę", "Schaden pro Minute"],
  "shell": ["pocisk", "Granate"],
  "your hull": ["Twój kadłub", "deine Wanne"],
  "your turret": ["Twoja wieża", "dein Turm"],
  "your side": ["Twój bok", "deine Seite"],
  "You spot them / they spot you": ["Ty wykrywasz jego / on wykrywa Ciebie", "Du siehst ihn / er sieht dich"],
  "spotting": ["wykrycie", "Aufklärung"],
  "No opponents in the data – add them in the “Add” field.": ["Brak danych o przeciwnikach – dodaj ich polem „Dodaj”.", "Keine Gegner in den Daten – füge sie im Feld „Hinzufügen“ hinzu."],
  // --- command.js ---
  "open line of fire": ["otwarta linia strzału", "freie Schusslinie"],
  "cover on the sides": ["osłony po bokach", "Deckung an den Seiten"],
  "mixed terrain": ["teren mieszany", "gemischtes Gelände"],
  "{label}, while you are at the spawn": ["{label}, dopóki stoisz na spawnie", "{label}, solange du am Spawn stehst"],
  "you support {n}% of nearby targets": ["wesprzesz {n}% celów w pobliżu", "du unterstützt bei {n} % der nahen Ziele"],
  "route {n} m, turns back here": ["trasa {n} m, tu zawraca", "Route {n} m, kehrt hier um"],
  "observation post": ["stanowisko obserwacyjne", "Beobachtungsposten"],
  "sees {n}% of typical targets": ["widzi {n}% typowych celów", "sieht {n} % der typischen Ziele"],
  ", you can hit {n}% of them": [", z nich trafisz {n}%", ", davon triffst du {n} %"],
  "cover from enemy artillery": ["osłona przed wrogą artą", "Deckung vor gegnerischer Artillerie"],
  "Click to highlight on the map": ["Kliknij, by wyróżnić na mapie", "Klicken, um auf der Karte hervorzuheben"],
  "Tanks from the loading-screen list.": ["Czołgi z listy na ekranie ładowania.", "Panzer aus der Liste des Ladebildschirms."],
  "No battle in progress: typical kinds of tanks.": ["Bez trwającej bitwy: typowe rodzaje czołgów.", "Kein laufendes Gefecht: typische Panzerarten."],
  "Your support calculated from: {label}.": ["Twoje wsparcie liczone z: {label}.", "Deine Unterstützung berechnet von: {label}."],
  "No spot (too little data, or you cannot reach targets from here): {list}.": ["Bez miejsca (za mało danych albo stąd nie dosięgasz celów): {list}.", "Keine Stelle (zu wenige Daten oder Ziele von hier nicht erreichbar): {list}."],
  "First 2 minutes, your half of the map. A hint from past battles and terrain (without bushes), not a ranking.": ["Pierwsze 2 minuty, Twoja połowa mapy. Podpowiedź z dawnych bitew i terenu (bez krzaków), nie ranking.", "Erste 2 Minuten, deine Kartenhälfte. Ein Hinweis aus früheren Gefechten und Gelände (ohne Büsche), keine Rangliste."],
  "Commander view · first clash": ["Widok dowódcy · pierwsze starcie", "Kommandantenansicht · erstes Aufeinandertreffen"],
};

// Rodzaje czołgów w widoku dowódcy: [jeden, kilka]
const ROLE_NAMES = {
  en: { sniper: ["sniper", "snipers"], assault: ["assault", "assault"], support: ["support", "support"],
        universal: ["versatile", "versatile"], break: ["breakthrough", "breakthrough"],
        wheeled: ["wheeled", "wheeled"], tracked: ["tracked", "tracked"] },
  pl: { sniper: ["snajperski", "snajperskie"], assault: ["szturmowy", "szturmowe"], support: ["wsparcia", "wsparcia"],
        universal: ["uniwersalny", "uniwersalne"], break: ["przełamania", "przełamania"],
        wheeled: ["kołowy", "kołowe"], tracked: ["gąsienicowy", "gąsienicowe"] },
  de: { sniper: ["Scharfschütze", "Scharfschützen"], assault: ["Sturm", "Sturm"],
        support: ["Unterstützung", "Unterstützung"], universal: ["Allrounder", "Allrounder"],
        break: ["Durchbruch", "Durchbruch"], wheeled: ["Radfahrzeug", "Radfahrzeuge"],
        tracked: ["Kettenfahrzeug", "Kettenfahrzeuge"] },
};

let LANG = "en";

function T(text, vars = {}) {
  const i = { pl: 0, de: 1 }[LANG];
  const out = i === undefined || !TEXTS[text] ? text : TEXTS[text][i];
  return out.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
}

// "3 bitwy": samo słowo w odpowiedniej formie
function battlesWord(k) {
  if (LANG === "en") return k === 1 ? "battle" : "battles";
  if (LANG === "de") return k === 1 ? "Gefecht" : "Gefechte";
  const d = k % 10, dd = k % 100;
  return k === 1 ? "bitwa" : d >= 2 && d <= 4 && (dd < 12 || dd > 14) ? "bitwy" : "bitew";
}

// "z 3 bitew": w polskim i niemieckim inny przypadek niż w battlesWord
function fromBattles(k) {
  if (LANG === "en") return `from ${k} ${battlesWord(k)}`;
  if (LANG === "de") return `aus ${k} ${k === 1 ? "Gefecht" : "Gefechten"}`;
  return `z ${k} ${k === 1 ? "bitwy" : "bitew"}`;
}

// Wybór z listy (zapamiętany w przeglądarce) ma pierwszeństwo przed `language` z config.toml.
function initLanguage(fromConfig) {
  const saved = localStorage.getItem("lang");
  LANG = saved in LANGS ? saved : fromConfig in LANGS ? fromConfig : "en";
  const sel = document.getElementById("langSel");
  sel.innerHTML = Object.entries(LANGS).map(([id, name]) => `<option value="${id}">${name}</option>`).join("");
  sel.value = LANG;
  sel.addEventListener("change", () => { localStorage.setItem("lang", sel.value); location.reload(); });
  if (LANG !== "en") translatePage();
}

// Stałe teksty z index.html, zanim skrypty dopiszą do strony cokolwiek własnego.
function translatePage() {
  document.documentElement.lang = LANG;
  document.title = T(document.title);
  const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (texts.nextNode()) {
    const node = texts.currentNode, key = node.nodeValue.trim().replace(/\s+/g, " ");
    if (TEXTS[key]) node.nodeValue = node.nodeValue.replace(/\S[\s\S]*\S|\S/, () => T(key));
  }
  for (const attr of ["title", "placeholder", "aria-label"]) {
    for (const el of document.querySelectorAll(`[${attr}]`)) el.setAttribute(attr, T(el.getAttribute(attr)));
  }
}
