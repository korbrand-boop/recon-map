# recon-map

[English](README.md) · [Polski](README.pl.md) · **Deutsch**

## 🧠 Eine Karte für World of Tanks, die beim Spielen von selbst lernt

**Du spielst. Sie merkt es sich.** Nach jedem Gefecht fügt Recon Map es seinem Wissen hinzu: wo Panzer
überlebt haben, von wo sie Schaden gemacht haben, welchen Weg der Gegner nahm und wo Fehler endeten. Beim nächsten Gefecht
auf dieser Karte sind die Hinweise schon um ein Gefecht klüger. Ohne Klicken, und nichts wird ins Netz geschickt.

**Jedes Gefecht, ob gewonnen oder verloren, bringt deiner Karte etwas bei.**

Du siehst sie im Browser, auf dem zweiten Monitor. Sie erkennt das laufende Gefecht selbst (Karte, Spawn
und deinen Panzer) und zeigt Positionen für deine Klasse: LT, MT, HT, TD oder SPG.

💬 **Ein Problem oder eine Idee? Entwickeln wir Recon Map gemeinsam weiter!** Schreib in den
[GitHub-Diskussionen](https://github.com/procrastinating-pro/recon-map/discussions), was nicht funktioniert, was fehlt
und was sich in deinen Gefechten bewährt. Gib bei einem Problem dein System, die Programmversion und die Fehlermeldung an.
Auch Codebeiträge sind willkommen.

### ⬇️ Herunterladen

| System | Installer | Installation |
|---|---|---|
| 🪟 **Windows** 10/11 (64-Bit) | [`.exe` herunterladen](https://github.com/procrastinating-pro/recon-map/releases/latest) | `recon-map-…-setup.exe` ausführen |
| 🐧 **Linux**: Debian 12+, Ubuntu 24.04+ | [`.deb` herunterladen](https://github.com/procrastinating-pro/recon-map/releases/latest) | `sudo apt install ./recon-map_*_all.deb` |

Die Links öffnen die neueste Version; wähle die Datei aus der Liste „Assets“. Details: [Installer](#installer).

❤️ **Gefällt dir Recon Map?** Das Programm ist kostenlos. Wenn du die Entwicklung unterstützen möchtest, kannst du
[procrastinating-pro auf GitHub sponsern](https://github.com/sponsors/procrastinating-pro).

> **Inoffizielles Fan-Tool.** Das Projekt steht in keiner Verbindung zu Wargaming.net und wird von
> Wargaming.net weder unterstützt noch genehmigt. „World of Tanks“ und „Wargaming“ sind Marken von Wargaming.net.
> Das Repository enthält Code und einige Screenshots, aber keine Spieldateien. Minikarten, Höhenkarten und Fahrzeugdaten liest das
> Programm lokal aus deiner Spielinstallation aus (`data/`, außerhalb des Repos). Verbreite sie nicht,
> denn sie gehören Wargaming. Nutzung auf eigene Gefahr; die Spielregeln behandelt der Abschnitt
> [Einhaltung der Spielregeln](#einhaltung-der-spielregeln).

## Was du als Spieler davon hast

Das Gefecht lädt und du überlegst, wohin du fahren sollst? Recon Map erkennt Karte, Panzer
und Spawn selbst und zeigt auf dem zweiten Monitor, was auf dieser Karte in früheren Gefechten funktioniert hat.

- **Wohin fahren:** bis zu drei beste Positionen für deine Klasse.
- **Ob du rechtzeitig da bist:** deine typische Ankunftszeit und die früheste typische Zeit des Gegners.
- **Womit du rechnen musst:** wo Gegner meist stehen, von wo TDs schießen und wo deine Klasse am häufigsten zerstört wird.
- **Wo du Deckung findest:** vor Artillerie geschützte Stellen und Hull-down-Stellungen.
- **Worauf du schießt:** dein Panzer gegen jeden Gegner im Gefecht: Durchschlag, Schusszahl, Aufklärung, DPM.
- **Du spielst Artillerie?** Die häufigsten Ziele, und wohin die Granate kommt oder wo ein Gebäude oder Hügel sie aufhält.

Während des Gefechts klickst du nichts an, und danach fügt das Programm es selbst zu den Daten hinzu.
**Es zeigt nicht, wo Gegner jetzt sind**, sondern nur, wo sie meist waren, wie ein Kartenguide.

**Am Anfang ist die Karte fast leer**, weil sie aus deinen Replays lernt. Schneller füllt sie der
[Import von Replays anderer Spieler](#replays-anderer-spieler-importieren). So fängst du an: [neueste Version herunterladen](https://github.com/procrastinating-pro/recon-map/releases/latest)
und im Spiel die Replay-Aufzeichnung auf „Alle“ stellen.

## So sieht es aus

![Tiger II auf Prokhorovka: beste Positionen, Sichtfeld, typische Gegnerpositionen, Startplan und Aufstellungen](docs/img/de/battle-ht.jpg)

*Schwerer Panzer: beste Positionen P1–P3, typische Gegnerpositionen, Startplan und Aufstellungen. Abgedunkelt im blauen Kreis: was von P1 aus nicht sichtbar ist.*

![Duellmatrix: Durchschlag, Schusszahl, Aufklärung und DPM gegen jeden Gegner](docs/img/de/matchup-matrix.jpg)

*Duellmatrix: alle Granaten deines Panzers und jedes Gegners.*

![Artillerie auf Karelia: Kommandantenansicht, Ziele, Positionen und Stellen, die die Granate nicht erreicht](docs/img/de/artillery.jpg)

*Artillerie: Kommandantenansicht mit Stellen für Verbündete D1, D2… für das erste Aufeinandertreffen, Route eines Rad-LT, typische Ziele und Stellen, die die Granate nicht erreicht (grau, schräge Streifen).*

<details>
<summary>Mehr: der Stil „Heatmap“</summary>

![Prokhorovka im Stil Heatmap](docs/img/de/heatmap.jpg)

*Dasselbe Prokhorovka im Stil „Heatmap“.*

</details>

Karten und Statistiken sind echt, Gefecht und Aufstellungen sind Beispiele. Die Minikarten auf den Screenshots gehören Wargaming.net.

## Wie die Statistiken berechnet werden

Alles stammt aus Replays: deinen eigenen und den importierten. Die Karte ist in ein Raster von 64 × 64 Feldern geteilt,
und das Programm speichert, was in jedem Feld passiert ist, getrennt nach Klasse, Spawn und Gefechtsphase.

| Was du siehst | Wie es berechnet wird |
|---|---|
| **Beste Positionen (P1–P3)** | halb und halb: an der Stelle verbrachte Zeit und von dort verursachter Schaden. Die Zeit zerstörter Panzer zählt nur zu 25 % |
| **Wo Gegner sind** | wie viel Zeit Gegner dort verbrachten, während sie aufgeklärt waren (◇-Symbole und TD-Linien: nur im Stand) |
| **Wo deine Klasse zerstört wird** | Stellen, an denen Panzer deiner Klasse von deinem Spawn zerstört wurden |
| **Ankunftszeit** | 20. Perzentil, also war etwa jeder fünfte Panzer so schnell oder schneller dort |
| **„Du bist zuerst da“** | deine Klasse ist mindestens 5 s vor dem frühesten typischen Gegner im Umkreis von 100 m dort |
| **Artilleriedeckung, Hull-down, Sichtfeld** | aus dem Gelände berechnet; Deckung und Sichtfeld auch aus Gebäuden |
| **Duellmatrix** | Panzerdaten aus den Spieldateien, in der Top-Konfiguration |

**Panzerstufe:** Je näher an deiner Stufe, desto mehr zählt etwas: gleiche Stufe 100 %, eine entfernt 50 %,
zwei 25 %, weiter 10 %. Bei deiner Klasse in deinem Team zählt die Stufe des Panzers, beim Rest die Stufen des ganzen Gefechts.

**Wie sehr du dem trauen kannst:** Bei jeder Ebene steht **n**, die Zahl der Panzer in den Daten, und ⚠ bedeutet, dass es zu wenige sind.
Sinnvoll wird es ab etwa 30 Gefechten pro Karte. Bei P1–P3 siehst du auch, **aus wie vielen Gefechten** die Position stammt:
„1 Gefecht“ ist ein Einzelfall und keine bewährte Stelle.

**Was die Statistiken nicht sagen:**

- Es sind keine Siegchancen. Gewonnene und verlorene Gefechte zählen gleich.
- Gegner erscheinen im Replay erst nach der Aufklärung, daher hinterlässt ein versteckter TD oder Artillerie womöglich keine Spur.
- Eine häufige Position ist nicht immer gut, vor allem bei wenigen Daten.

## Ebenen

| Deine Klasse | Ebenen |
|---|---|
| **SPG** | häufigste Ziele (Gegner steht still, gewichtet: HT/TD > MT > SPG > LT) · Positionen von Artillerie, die überlebt und Schaden macht · wo gegnerische Artillerie steht · wo Artillerie zerstört wird |
| **LT / MT / HT / TD** | gute Positionen für deine Klasse (Überleben + verursachter Schaden) · wo Gegner meist sind · Linien gegnerischer TDs · Feuerzonen gegnerischer Artillerie · wo deine Klasse am häufigsten zerstört wird |

**Gute Positionen** sind zur Hälfte die dort verbrachte Zeit (bei zerstörten Panzern mit dem Gewicht `dead_weight`,
standardmäßig 0,25) und zur Hälfte der von dort verursachte Schaden (das Verhältnis stellt `damage_share` in `config.toml` ein).
Schaden und Zerstörungen stammen aus den im Replay aufgezeichneten Treffern (`Vehicle.onHealthChanged`:
wer, wen, wie viele HP). Ein Schuss zählt am Ort des Schützen, eine Zerstörung am Ort des Opfers.

Bei jeder Ebene steht **n**, also wie viele Fahrzeuge der Klasse in den Daten sind. Unter n = 10
erscheint ⚠: Die Ebene ist nur eine grobe Orientierung. Mehr Daten bringt der Import von Replays anderer Spieler.

Jede Ebene lässt sich nach Spawn und Gefechtsphase filtern (0–2 min, 2–6 min, 6+ min, automatisch nach der Uhr).
Ein Klick auf die Karte zeichnet die Kreise für Geschützreichweite und Sicht. Das Raster A–K / 1–0 ist wie im Spiel.

### Welche Gefechte zählen

- **Nur der Standardmodus.** Begegnungsgefecht, Angriff, Ansturm (7 gegen 7) und Frontlinie nutzen
  andere Basen und Spawns und werden deshalb übersprungen; `build` und `import` melden, wie viele es waren.
- **Gewichtung nach Stufe** (Schalter im Panel, standardmäßig an). Ein Gefecht, in dem ein Panzer
  deiner Stufe hätte spielen können, zählt voll, eine Stufe entfernt halb, zwei ein Viertel, weiter 10 %.
  Panzer **deiner Klasse** in deinem Team (gute Positionen, Zerstörungen, Ankunftszeiten) werden nach derselben
  Skala gewichtet, aber nach ihrer **eigenen** Stufe: Für einen Schweren der Stufe VIII zählt eine Acht voll, eine Sieben halb.
  Es zählen die Verhältnisse, daher verschwindet die Karte nicht, wenn alle Gefechte aus anderen Stufen stammen. Das Panel zeigt,
  wie viele Gefechte und Panzer deiner Klasse aus deiner Stufe sind. **n** bleibt die echte Fahrzeugzahl, und ⚠ berücksichtigt die Gewichte.

## Taktische Markierungen

Der Standardstil zeigt statt Flecken **schraffierte Flächen mit Konturen** (dünne Kontur = 30 %
Intensität, dicke = 65 %), dazu Symbole in einem vereinfachten APP-6-Stil:

| Symbol | Bedeutung |
|---|---|
| blaues Rechteck **P1–P3** | beste Positionen deiner Klasse (Überleben + Schaden) |
| rote Raute | wo die gegnerische Klasse in dieser Gefechtsphase meist steht |
| Zeichen im Rahmen | Schrägstrich = LT (Aufklärung), Oval = MT, Oval mit Strich = HT, Λ = TD, Kreis = Artillerie |
| blauer Bogen **HD** | Hull-down-Stellung (aus dem Gelände, nur wo dein Team fährt) |
| rot gestrichelt **PL 1:00** | Phasenlinie: wie weit der Gegner in dieser Zeit typischerweise frühestens kommt |
| grüne Kreuzschraffur | Gelände blockiert die Granaten der gegnerischen Artillerie (wenn du Artillerie spielst: nur grüne Kontur) |
| weißes × | Zerstörungen deiner Klasse |
| Abdunklung im Kreis | was vom Analysepunkt aus nicht sichtbar ist (Gelände und Gebäude) |
| graue schräge Streifen mit weißem Umriss (Artillerie) | vom Analysepunkt kommt die Granate dort nicht an, weil Gelände oder ein Gebäude im Weg ist |
| blauer Kreis **DU** | deine Live-Position (Option, abschaltbar) |
| OBJ · BASIS | Basen: blau durchgezogen = deine, rot gestrichelt = die gegnerische |

Am Anfang sind alle Ebenen und Optionen an; was du abschaltest, merkt sich der Browser.

Auf einem breiten Bildschirm passt alles ohne Scrollen: die Karte in der Mitte, Plan und Aufstellungen links (mit Artillerie:
Plan und Kommandantenansicht, die Aufstellungen rechts), Einstellungen rechts. Bei wenig Platz wird der Text in den Panels kleiner.

Der Stil „Heatmap“ im Panel bringt die früheren Flecken zurück.

## Ohne Klicken: Analysepunkt, Startplan, Aufstellungen

Sichtfeld und Flugbahn der Artillerie werden von selbst berechnet. Der Analysepunkt wird in dieser Reihenfolge gewählt:
angeklickter Punkt (falls du klickst; „Zurücksetzen“ kehrt zur Automatik zurück) → deine Live-Position (Option)
→ dein Spawn im laufenden Gefecht → die beste Position (Artillerie: das P mit den meisten abgedeckten Zielen,
andere Klassen: P1). Das Panel zeigt „Berechnet von: …“.

- **Startplan**: für P1–P3 die Zahl der Gefechte, aus denen die Position stammt (deine Klasse stand dort
  mindestens 5 s oder traf von dort, in der gewählten Phase; 1 = Einzelfall), die typische Ankunftszeit deiner Klasse und die früheste
  Ankunft des Gegners im Umkreis von 100 m (mit Klasse), mit dem Urteil „du bist zuerst da“ oder „der Gegner kann zuerst da sein“
  (5 s Reserve). Für Artillerie zusätzlich **du triffst N % der Ziele**: welchen Anteil der typischen Gegnerpositionen
  (Zielebene) die Granate von dieser Position erreicht, Flugbahn über Gelände und Gebäude berechnet.
  Ein Klick auf die Zeile setzt den Analysepunkt auf diese Position.
- **Aufstellungen**: Gegner und Verbündete, nach Klassen gruppiert, mit Stufen. Das ist dieselbe
  Liste, die das Spiel auf dem Ladebildschirm zeigt (das Paket mit der Arenaliste am Anfang der Aufzeichnung).
  Geprüft an 1710 von 1710 Fahrzeugen aus Replays. Die Duellmatrix zeigt dann genau
  die Gegner aus dem laufenden Gefecht. Die Artilleriedeckung wird mit der Ballistik der tatsächlichen gegnerischen
  Artillerie berechnet, und wenn es keine gibt, verschwindet die Ebene und das Panel sagt es.
- **Meine Live-Position** (Option im Panel, abschaltbar): Aus der Aufzeichnung des laufenden Gefechts wird
  nur die Position **deines eigenen** Fahrzeugs gelesen, also das, was du im Spiel ohnehin siehst. Das gibt
  kein verborgenes Wissen; Positionen anderer Fahrzeuge speichert das Programm nicht. Der Server liefert sie
  nur, wenn die Seite mit eingeschalteter Option danach fragt.

## Kommandantenansicht (Artillerie)

Mit Artillerie hast du Zeit, dich umzusehen. Das Panel „Kommandantenansicht“ und die türkisen Symbole **D1, D2…** zeigen,
wo Verbündete des jeweiligen Typs nützlich sind, damit du sie **beim ersten Aufeinandertreffen** unterstützen kannst. Unabhängig
von der gewählten Phase zählen die ersten 2 Minuten und nur deine Kartenhälfte: Felder, zu denen dein Team einen kürzeren Weg
hat als der Gegner (wenn die Karte nur Gefechte von einem Spawn hat: kürzer in gerader Linie), mit typischen Zielen im Umkreis von 500 m. Im Gefecht kommen die Typen
aus der Panzerliste des Ladebildschirms, ohne Gefecht siehst du typische Arten. Ein Klick auf die Zeile hebt die Stelle hervor.

- **MT, HT, TD**: Die Stellen wählen die Replays (gute Positionen der Klasse, ohne Spawnfelder), das Gelände
  beschreibt sie: freie Schusslinie, Deckung an den Seiten (Gebäude oder Böschung), Hull-down, Deckung vor gegnerischer Artillerie.
  Die Rolle aus den Spieldateien verschiebt die Wahl: Scharfschützen zu offenen Stellen, Sturmpanzer zu gedeckten.
- **LT nach Aufklärung, nicht nach Schaden.** Ein Kettenfahrzeug bekommt einen Posten, von dem die meisten typischen
  Gegnerpositionen sichtbar sind (nicht näher als 150 m), ein Radfahrzeug eine Route vom Spawn bis zu dem Punkt, an dem es umkehren sollte.
  Die Route verläuft über Felder, die in den Replays jemand befahren hat.
- **Du unterstützt bei N % der nahen Ziele**: welchen Anteil der typischen Ziele 50–400 m von dieser Stelle deine
  Granate erreicht. Berechnet vom angeklickten Punkt oder deiner Position, und solange du am Spawn stehst, von der besten Position P.

Einschränkungen:

- **Es ist ein Hinweis, keine Rangliste.** In 114 Gefechten sagte das Gelände allein nicht voraus, wo ein Panzer gut abschneidet,
  und Stellen aus anderen Gefechten auf derselben Karte nur schwach. Die Rolle sagt, wie solche Panzer meist spielen; ob es
  das Ergebnis verbessert, Rolle und Stelle abzustimmen, haben wir nicht geprüft.
- Die meisten Stellen stammen bisher aus einem einzigen Gefecht (gelbes „aus 1 Gefecht“).
- Büsche sind nicht in den Daten: Man weiß, von wo ein LT den Gegner sieht, aber nicht, wo er sich verstecken kann.
- Die Ansicht weiß nicht, wo Verbündete jetzt sind, und verfolgt sie nicht (siehe „Einhaltung der Spielregeln“).

## Ankunftszeiten (Phasenlinien)

Für jedes Kartenfeld: wann Fahrzeuge es zum ersten Mal erreichen, ab Beginn
des Gefechts, in Schritten von 10 s. Gezeigt wird das 20. Perzentil, also „typischerweise frühestens“
und kein einzelner Rekord. Datenlücken bis 10 s werden mit einer geraden Linie gefüllt. Es zählt nur
das Team des Aufzeichnenden, denn Verbündete sind im Replay immer sichtbar, Gegner nur nach der Aufklärung.
Die Zeiten des Gegners stammen also aus Replays vom gegenüberliegenden Spawn. Dabei hilft der Import.
Unter dem Mauszeiger siehst du die Zeiten pro Klasse, z. B. „Gegner frühestens: LT 0:25 · MT 0:40 · HT 1:20“.

## Duellmatrix

Die Schaltfläche **Duellmatrix** in der oberen Leiste zeigt statt der Karte einen Vergleich des gewählten Fahrzeugs mit den häufigsten Gegnern aus deinen Replays
(±2 Stufen). Gegner kannst du von Hand hinzufügen. Jede Granate hat eine eigene Tabelle: In der ersten steht die
Standardgranate von dir und dem Gegner, in der zweiten die zweite, in der dritten die dritte (meist HE). Spalten:

- **Du → er**: dein Durchschlag auf der gewählten Entfernung gegen die nominale Panzerung der Wanne
  (vorn, Seite, Heck) und des Turms. Farben: grün ≥ 1,8×, gelb 1,1–1,8× (winkelabhängig),
  rot < 1,1×. **OVM** bedeutet Kaliberüberlegenheit (Kaliber > 3× Plattendicke).
- **Er → du**: dasselbe für seine Granate gegen deine Panzerung.
- **Schüsse**: wie viele durchschlagende Treffer bis zur Zerstörung nötig sind.
- **Aufklärung**: aus welcher Entfernung du ihn siehst und er dich, beide im Stand:
  `Reichweite − (Reichweite − 50) · Tarnung`, ohne Büsche.
- **DPM**: Schaden pro Minute mit der Granate, Durchschlag vorausgesetzt (HE richtet ohne ihn viel weniger Schaden an).
  Farbe: Vergleich mit der Standardgranate der anderen Seite.

In dieser Ansicht sind die Kartenpanels ausgeblendet. Fahrzeug und Sichtbonus stellst du in der Kartenansicht ein.

Die Standardentfernung ist der Median der Entfernungen, aus denen deine Klasse auf dieser Karte getroffen hat (aus Replays).
Die Panzerung ist **nominal, ohne Neigung**: In der Praxis ist sie, besonders vorn, oft viel dicker.
Der Durchschlag sinkt linear zwischen 100 und 500 m (`piercingPower` aus den Spieldateien).

## Geländeanalyse

`extract` speichert eine Höhenkarte jeder Karte (`data/maps/<Karte>/terrain.npz`, Rasterweite 1,56
oder 3,125 m, aus den Kacheln `spaces/<Karte>/*.cdata_processed`).

- **Sichtfeld**: dunkelt vom Analysepunkt aus ab, was aus Geschützhöhe
  (2,3 m) innerhalb der Sichtweite nicht sichtbar ist.
- **Artillerie: wohin die Granate kommt**: die niedrige Flugbahn vom Analysepunkt zu jeder Stelle,
  mit Granatengeschwindigkeit, Schwerkraft und maximaler Rohrerhöhung aus den Spieldateien (gewählte Artillerie oder
  typische Artillerie der Stufe) und mit dem Höhenunterschied. Graue schräge Streifen bedeuten, dass Gelände
  oder ein Gebäude die Flugbahn blockiert, Abdunklung, dass das Ziel außer Reichweite ist. Unter dem Mauszeiger siehst du
  „Flugzeit ~3.2 s“ oder „Gelände oder Gebäude blockiert die Granate – kein Treffer“. Auf kurze Entfernung ist die Flugbahn sehr
  flach (auf 150 m steigt sie einige Meter), daher blockieren Häuser in Städten viel.
- **Artilleriedeckung**: Für die Positionen, an denen gegnerische Artillerie meist steht, wird die niedrige Flugbahn
  einer typischen Artillerie deiner Stufe zu jedem Feld berechnet. Schneidet das Gelände sie, ist das Feld
  gedeckt. Nur dort angezeigt, wo dein Team unterwegs ist.
- **Hull-down**: ein Kamm 0,8–2,1 m über dem Boden 4–16 m vor dem Fahrzeug, in der Richtung, aus der
  der Gegner meist kommt (±20°), mit freier Sicht aus Turmhöhe 30–300 m weiter.

**Gebäude** (ab Datenversion 3): `extract` liest aus `spaces/<Karte>/space.bin` statische
Objekte (Abschnitte BSMI: Instanzmatrizen, BSMO: Bounding-Boxen und Modellnamen). Übernommen werden Gebäude, Mauern,
Waggons und Wracks ab 2 m Höhe, als Quader aus der Bounding-Box des Modells, gespeichert in `terrain.npz`
als Höhe der Oberkante (`obj_dm`, Raster ca. 1 m). Sichtfeld, Flugbahn der Artillerie, Artilleriedeckung
und der Blick über den Kamm bei Hull-down berücksichtigen sie (der HD-Kamm selbst ist nur Gelände). Einschränkungen:

- die Bounding-Box ist manchmal größer als die Wände (z. B. ein L-förmiges Haus), daher ist das Sichtfeld in dichter Bebauung zu klein.
  Auf Ensk und Berlin hält das Programm nur 33–39 % der Treffer aus Replays für möglich, auf offenen Karten ca. 75 %;
- Dächer, Halleninnenräume und ein Teil der Ruinen fehlen, weil Panzer darunter und hindurch fahren;
- liegt eine Position P in einem Gebäude, wird die Sicht von der nächsten freien Stelle berechnet (bis 30 m);
- Hindernisse 10 m um den Schützen und 4 m am Ziel werden ignoriert (ein Panzer steht nicht in einem Gebäude);
- **Felsen, Bäume und Büsche fehlen**: Hügel sind in der Höhenkarte, und ein Quader um einen
  Felsen würde viel mehr verdecken als im Spiel. Zerstörbare Häuser zählen als intakt.

## Reichweiten aus den Spieldateien

`extract` speichert in `data/vehicle_specs.json` die Daten jedes Fahrzeugs in der Top-Konfiguration,
also mit dem letzten Turm und dem Geschütz der höchsten Stufe. Gespeichert werden Name, Stufe, Sichtweite
(`circularVisionRadius`), Geschützreichweite und Geschwindigkeit der Standardgranate.

- **Das Fahrzeug** stellt sich nach der Gefechtserkennung selbst ein. Du kannst es auch im Panel eintippen, die Wahl
  wird gespeichert. Das Fahrzeug bestimmt die Klasse und beide Reichweitenkreise.
- **Geschützreichweite** = `min(maxDistance, v²·sin(2θ)/g)`, θ ist die maximale Rohrerhöhung (≤ 45°).
  Für Panzer ergibt das `maxDistance` (720 m), für Artillerie die ballistische Reichweite, z. B. G.W. Panther 1299 m.
- **Sicht**: Grundwert plus gewählter Bonus (Besatzung, Optik), wie im Spiel auf 445 m begrenzt.
- **Artillerie**: Nach einem Klick auf deine Position sind Ziele außerhalb der Geschützreichweite abgeblendet.
  Der Hinweis unter dem Mauszeiger zeigt Entfernung und ungefähre Flugzeit der Granate oder
  „außer Reichweite“. Die Flugzeit gilt für flaches Gelände und die niedrige Flugbahn.

## Gefechtserkennung live

Sie braucht keine gesammelten Daten. Alle Quellen sind Dateien, die das Spiel selbst schreibt:

| Was | Woher | Wann |
|---|---|---|
| Karte | `game.log`: `[SPACE] Loading space: spaces/<Karte>` | Ladebildschirm |
| dein Panzer → Klasse | `game.log`: `Tips context for battle: ... compactDescr = N` + `data/vehicle_ids.json` | ~2 s später |
| dein Team | Startposition deines Fahrzeugs (`Avatar.set_playerVehicleID` im Log) in `replays/temp.wotreplay` gegen die Basen aus `meta.json` | Beginn des Countdowns |
| beide Aufstellungen | `replays/temp.wotreplay`: Fahrzeugliste der Arena (Name, Panzer, Team), wie auf dem Ladebildschirm | Beginn des Countdowns |
| deine Position (Option) | `replays/temp.wotreplay`: Positionspakete **nur deines** Fahrzeugs, fortlaufend gelesen | laufend |
| Rückkehr in die Garage | `game.log`: Laden des Garagenbereichs (`h41_…`) | sofort |

Während des Gefechts ist `temp.wotreplay` ein roher Paketstrom ohne JSON-Kopf (Kopf
und Verschlüsselung ergänzt das Spiel nach dem Gefecht). Das Team wird also nur mit eingeschalteter Replay-Aufzeichnung erkannt.
Auf Karten ohne Basen (z. B. Angriff, Sondermodi) musst du den Spawn von Hand wählen.

## Einhaltung der Spielregeln

Das Programm liest **nicht** den Speicher des Spiels, verändert den Client **nicht** und zeigt **nichts**
über das laufende Gefecht, was du im Spiel nicht ohnehin siehst: Karte, dein Team, dein Panzer, die Aufstellungen
beider Teams (Ladebildschirm, Teamlisten) und optional deine eigene Position (Minikarte).
Aus der Aufzeichnung des laufenden Gefechts liest es niemals Positionen anderer Spieler. Die Heatmaps sind Statistiken aus
früheren Gefechten, also dasselbe Wissen wie in Kartenguides.
Baue das nicht zu einem Overlay im Spiel um und füge keine Live-Verfolgung von Gegnern hinzu, denn das
fällt unter verbotene Mods.

## Sprache

Seite, Programmmeldungen und Installer gibt es auf Englisch (Standard), Polnisch und Deutsch.

- **Seite:** Sprachliste in der oberen Leiste. Der Browser merkt sich die Wahl.
- **Meldungen im Terminal und Standardsprache der Seite:** `language = "de"` in `config.toml` (`en`, `pl` oder `de`), danach neu starten.
- **Der Windows-Installer** nutzt die Systemsprache, und wenn es keine dieser drei ist, Englisch.
- Karten- und Panzernamen stammen aus den Replays und Spieldateien, sind also in der Sprache deines Clients.

## Schnellstart

```bash
./wot.sh            # bereitet alles vor, startet den Server im Hintergrund und öffnet den Browser
./wot.sh update     # nach einem Spielpatch / ab und zu: Abhängigkeiten, Code, Karten, Heatmaps
./wot.sh stop | restart | status | logs
./wot.sh import ~/Downloads/replays   # Replays anderer Spieler (Dateien, Ordner, .zip)
./wot.sh autostart on  # der Server startet mit dem Spiel und endet mit ihm
```

`./wot.sh` kopiert bei jedem Start neue Replays aus dem Spiel nach `data/replays_archive/`
(ohne Duplikate, daher bleibt auch bei „nur letztes Gefecht“ jedes Gefecht erhalten), erstellt
die Heatmaps neu, wenn etwas dazugekommen ist, und führt bei einer neuen Spielversion `extract` erneut aus.

## Automatische Aktualisierung nach dem Gefecht

Ein laufender Server aktualisiert die Daten selbst: Nach der Rückkehr in die Garage (aus `game.log`, zusätzlich jede Minute)
kopiert er das neue Replay ins Archiv, fügt dieses eine Gefecht der Heatmap seiner Karte hinzu (ca. 0,2 s)
und aktualisiert die Seite. Dort erscheint kurz „Heatmaps aktualisiert: +1 Gefecht (Karte)“.
Ein Neustart ist nicht nötig. Log: `./wot.sh logs`.

`./wot.sh update` ist weiterhin nützlich nach einem Spielpatch (neue Karten und Fahrzeuge) oder wenn du
alles von Grund auf neu berechnen willst (`--force`).

## Replays anderer Spieler importieren

Deine Gefechte ergeben ein paar Replays pro Karte, verlässliche Heatmaps brauchen Dutzende.
Lade Replays von Hand herunter (z. B. Pakete von wotreplays) und füge sie hinzu:

```bash
./wot.sh import ~/Downloads/replays         # Ordner (auch Unterordner)
./wot.sh import paket.zip gefecht.wotreplay # .zip und einzelne Dateien
```

Jede Datei wird geprüft. Abgelehnt werden beschädigte Dateien, Replays mit anderem Paketformat
(andere Spielversion), andere Modi als der Standardmodus und kleine Gefechte (unter 10 Fahrzeuge). Kopien landen in `data/replays_import/`
unter einem Namen aus der Prüfsumme, daher zählt dasselbe Replay nie doppelt, auch wenn es
schon im Archiv deiner Gefechte ist. Neue Gefechte kommen sofort in die Heatmaps, und ein laufender Server
bemerkt es selbst und aktualisiert die Seite. Ein Neustart ist nicht nötig.

Der Import sammelt alles, was in der Datei steht, auch Positionen anderer Spieler aus fremden Gefechten.
Das ist dasselbe Wissen wie in Kartenguides. Nichts davon betrifft das Gefecht, das du gerade spielst.

## Autostart mit dem Spiel

```bash
./wot.sh autostart on               # oder: on --no-browser
./wot.sh autostart status | off
journalctl --user -u wot-map-helper -f   # was er tut
```

Installiert einen systemd-Benutzerdienst (`~/.config/systemd/user/wot-map-helper.service`),
der alle 5 s prüft, ob der Prozess `WorldOfTanks.exe` läuft, also der Client unter Proton/Wine.
Das funktioniert unabhängig davon, ob du das Spiel über Steam oder den Launcher startest.

- **Das Spiel ist gestartet**: Datenaktualisierung (wie `./wot.sh start`), Serverstart
  und Öffnen der Seite im Browser, aber nur, wenn noch kein Tab offen ist.
- **Das Spiel ist beendet**: Nach 30 s ohne Spielprozess wird der Server gestoppt. Diese Reserve deckt
  einen Neustart des Clients nach einem Patch ab.

Der Dienst startet mit deiner Sitzung. Abschalten kannst du ihn mit `./wot.sh autostart off`.

## Installer

Fertige Dateien gibt es in der [neuesten Version](https://github.com/procrastinating-pro/recon-map/releases/latest):

| System | Datei | Installation |
|---|---|---|
| Debian 12+, Ubuntu 24.04+ | `recon-map_<Version>_all.deb` | `sudo apt install ./recon-map_<Version>_all.deb` |
| Windows 10/11 (64-Bit) | `recon-map-<Version>-setup.exe` | ausführen; braucht weder Administratorrechte noch Python |

Starte danach **Recon Map** aus dem Menü (unter Debian auch mit dem Befehl `recon-map`). Das Programm findet das Spiel selbst,
liest dessen Daten aus (beim ersten Mal und nach einem Patch dauert das länger), fügt neue Replays hinzu, startet den Server
und öffnet den Browser. Findet es das Spiel nicht, fragt es nach dem Ordner. Das Schließen des Fensters beendet das Programm.

- Daten und `config.toml`: `~/.local/share/recon-map/` oder `%LOCALAPPDATA%\recon-map\`.
  Die Deinstallation löscht sie nicht.
- Import: `recon-map import <Dateien oder Ordner>`, unter Windows
  `%LOCALAPPDATA%\Programs\recon-map\recon-map.cmd import <Dateien oder Ordner>`.
- Der Windows-Installer ist nicht digital signiert, daher kann SmartScreen warnen:
  „Weitere Informationen“ → „Trotzdem ausführen“.
- Autostart mit dem Spiel gibt es bisher nur in `wot.sh`.

Bauen unter Linux (Ergebnis in `dist/`): `packaging/build_deb.sh` und `packaging/build_windows.sh`
(benötigt `nsis`, `curl`, `unzip`, `pip`, Pillow). Veröffentlichung: `version` in `pyproject.toml` erhöhen
und den Tag `v<Version>` pushen; GitHub Actions baut, prüft und veröffentlicht beide Dateien.

## Installation aus dem Quellcode

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -e '.[dev]'
cp config.example.toml config.toml      # game_dir setzen
.venv/bin/python -m wotmap locate       # hilft, den Spielordner in Wine/Lutris/Steam zu finden
```

Steam (Snap): Der Spielordner ist `~/snap/steam/common/.local/share/Steam/steamapps/common/World of Tanks/eu`
(der Client liegt im Unterordner der Region). Geprüft mit Client v.2.4.2.2.

Im Spiel: **Einstellungen → Allgemein**, Replay-Aufzeichnung auf **„Alle“** stellen (bei „Letztes Gefecht“ überschreibt jedes Replay das vorige). Das ist für die automatische Erkennung und zum Sammeln von Daten nötig.

## Verwendung

```bash
.venv/bin/python -m wotmap extract          # Karten, Minikarten, Basen, Fahrzeugklassen aus den Spieldateien
.venv/bin/python -m wotmap build            # von Grund auf: Archiv + Importe + replays_dirs
.venv/bin/python -m wotmap import ~/heruntergeladene_replays
.venv/bin/python -m wotmap serve            # http://127.0.0.1:8765
```

Vorschau ohne das Spiel (Karte „Demo“, Zufallsdaten, http://127.0.0.1:8766):

```bash
.venv/bin/python scripts/make_demo.py
.venv/bin/python -m wotmap --config data-demo/config.toml serve
```

Die Demo hat einen eigenen Ordner `data-demo/` und rührt deine Daten in `data/` nicht an.

## Wenn build keine Positionen findet

Der Replay-Kopf ist stabil, aber das Paketformat ändert sich mit Patches. Führe aus:

```bash
.venv/bin/python -m wotmap inspect pfad/zum/gefecht.wotreplay
```

Es zeigt die Pakettypen und wie viele Positionen gefunden wurden. Bei 0 oder „die Fahrzeug-IDs passen nicht“ suche
einen häufigen Pakettyp und setze `position_packet` / `position_offset` in `config.toml`.

## Einschränkungen

- Genaue Positionen (Paket 0x0A) enthält das Replay nur für Fahrzeuge in der Nähe des Aufzeichnenden
  oder für aufgeklärte, auch bei Verbündeten. Die Ebenen zeigen also „wo man jemanden meist sieht“.
- Im Standardmodus haben die meisten Karten in den Spieldateien keine Spawnpunkte, nur Basen.
- Die Qualität hängt von der Zahl der Gefechte pro Karte und Spawn ab. Der Zähler steht im Panel; sinnvoll wird es ab ~30.
- Die Anfangsphase zählt ab der ersten Bewegung eines Fahrzeugs (Ende des Countdowns); die automatische Phase in der Oberfläche
  nimmt ~35 s vom Ladebildschirm bis zum Start an.
- Schaden ist nur sichtbar, wenn der Schütze in Reichweite des Aufzeichnenden war. Versteckte gegnerische Artillerie
  oder ein TD weit entfernt im Gebüsch haben keine Position, ihre Schüsse kommen also nicht in die Ebene.
- Reichweiten gelten für die Top-Konfiguration und die Standardgranate. Höhenunterschiede im Gelände sind nicht
  berücksichtigt: Bergab schießt Artillerie weiter, bergauf kürzer.
- Aufstellungen und Live-Position brauchen eine eingeschaltete Replay-Aufzeichnung (wie das Team aus dem Spawn).

## Lizenz

Code: MIT (Datei `LICENSE`). Die Lizenz umfasst weder Spieldateien noch daraus ausgelesene Daten
noch die auf den Screenshots sichtbaren Minikarten.

## Aufbau

```
wotmap/replay.py      .wotreplay-Parser (JSON-Kopf + Blowfish/zlib + Pakete)
wotmap/packed_xml.py  Decoder für das binäre XML von BigWorld
wotmap/gamefiles.py   extract aus res/packages/*.pkg
wotmap/heatmap.py     Aggregation: [Art, Team, Klasse, Phase, Zeile, Spalte]
wotmap/battles.py     jedes Gefecht einzeln gespeichert, gewichtete Summen (Stufe von Gefecht und Panzer)
wotmap/compose.py     Ebenen abhängig von der Klasse des Spielers
wotmap/command.py     Kommandantenansicht für Artillerie: Stellen für Verbündete nach Typ
wotmap/live.py        Gefechtserkennung aus game.log und temp.wotreplay
wotmap/autoupdate.py  fügt Gefechte nach der Rückkehr in die Garage hinzu, lädt nach einem Import neu
wotmap/importer.py    Import von Replays anderer Spieler
wotmap/server.py      HTTP (stdlib) + wotmap/web/ (Frontend)
wotmap/launcher.py    `start` für die Installer-Version (Gegenstück zu wot.sh)
wotmap/oscompat.py    Unterschiede Linux/Windows
wotmap/i18n.py        Sprache der Meldungen (die Seite hat ein eigenes Wörterbuch: wotmap/web/lang.js)
packaging/            Bau des .deb und des Windows-Installers
```
