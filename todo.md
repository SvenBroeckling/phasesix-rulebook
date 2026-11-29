# TODOs

## Generell

- [ ] Titelseite fonts größer machen, Abstände
- [ ] Charakterbogen ins PDF
- [ ] Arkana, Stress, etc. auch in den Einleitenden Kapiteln bei character_*.tex angeben?

## Intro/Story Kapitel

### Tirakan

* Die Welt Tirakan
* Die Jahrhunderte des Spiels
* Tirakans Reiche
* Im Gefüge der Sterne
* Masse und Gewichte

### Nexus

* Die Welt des NEXUS
* Die Organisation
* Körpermodifikationen
* Abteilung V
* Abteilung S
* Die Geschichte

### Phasesix
* ?

## Appendix

- [ ] Alle Anhänge: Epochen angeben
- [ ] Weapons: Descriptions fehlen
- [ ] Weapons: Formatierung (Keywords, etc.)
- [ ] Spells: is_ritual hat keine Bedeutung in den Regeln
- [ ] Riot Gear: Beschreibungen fehlen
- [ ] Riot Gear: Protection typen in die chapterbechreibung
- [ ] Templates: Beschreibungen fehlen
- [ ] Generell: API Homebrew raus
- [ ] Foes: Beschreibungen
- [ ] Foes: Mehr foes
- [ ] Zaubermodifikationen: Beschreibung hinzufügen
- [ ] Waffenmodifikationen: Beschreibungen

## Prüfung vom 29.11.2026

Einzelheiten, Fundstellen und Zitate stehen in `pruefung-2026-11-29.md`.

### Sofort

- [ ] "Heiliges Symbol von Ravenkind" (tirakan, phasesix) ist aus D&D "Curse of Strahd" übersetzt: auf der Seite löschen oder neu schreiben
- [ ] Erste Hilfe: `wounds_en.tex` (nur Boosts) an die deutsche Fassung angleichen (heilt die Hälfte der Erfolge)
- [ ] Energiebilanz Körpermodifikationen: Bedingung "Summe 0 oder größer" passt nicht zum Vorzeichen im Anhang (Verbraucher positiv, Erzeuger negativ)
- [ ] Gegner: `Foe.as_dict` exportiert die Aktionen nicht, alle Gegner stehen mit 2 Aktionen im Buch (Template liest schon `action_count`)
- [ ] Widerstände: "Physikalischer Schaden" macht etwa 47 Gegner unverwundbar, Schadensarten und die Wirkung eines Widerstands auf 1-Wunden-Treffer festlegen
- [ ] Deutscher Charakterbogen: Namen von Attributen und Fertigkeiten an Buch und Seite angleichen (Wachsamkeit, Stärke, Widerstand, Mut, Schusswaffen, Nachforschung, Zauberwirken, Geschichte, Auftreten, Täuschung, Überzeugung)
- [ ] Zaubern und Magiekunde: Attribute in `magic_*.tex` an Charakterkapitel und Seite angleichen (Willenskraft bzw. Charme)
- [ ] Zauberattribut: Tabelle Schule → Attribut ins Magiekapitel, oder Attribut je Zauber im Anhang drucken

### Booleans im Anhang

- [x] Schablonen: Zauberursprünge stehen als "Nekrologie True" in der Modifikatortabelle (96-mal). Ursprünge ohne True/False darstellen, etwa als "Ursprung: Nekrologie" (`appendix/templates/templates.tex`)
- [x] Zauber: "Konzentration" ist fest auf "Ja/Nein" geschrieben, im englischen Buch steht "Needs concentration: Nein" (`appendix/templates/spells.tex`). Über `\trans` übersetzen
- [x] Alle Templates auf weitere Booleans prüfen, die roh oder gar nicht gedruckt werden: `is_ritual`, `npc_only`, `is_mastery` (Filter `value` in `build` gibt Booleans als Ja/Nein aus, Ritual im Zauberkopf, Meisterschaft und NSC als Zeile unter dem Schablonennamen)

### Kapitel: Widersprüche

- [ ] nexus: zweite Zeile "Attribut: Charme" unter Heimlichkeit (`character_de.tex:142` steht außerhalb des `\wbif`)
- [ ] Prosa zu Untersuchen (Logik) und Einschüchtern (Willenskraft) in `character_*.tex` an die "Attribut:"-Zeilen angleichen
- [ ] Mindestwurf nicht nur durch "Meisterliche Präsenz" (auch "Gesegnet", Abstammung)
- [ ] Angeborener Schutz: auch aus Schablonen (Eisenhaut, Kampferprobt, Borkenhaut), Schutztyp nennen, im Kampfkapitel erklären
- [ ] Ausweichen: Abstammung oder Schablonen, "Geschicklichkeit" → Geschick, Waffen haben keine Belastung, Belastung oder Behinderung
- [x] Zielen (−2 Krit-Grenze) und Genauer Angriff (−1 Mindestwurf) zusammenführen, Seite sagt −1
- [ ] Aktion stehlen: deutsche Fassung wirkungslos, englische übernehmen
- [ ] Gnadenstoß: DE sterbend, EN dead, "schlafend" definieren oder streichen
- [ ] Tirakan-Beispiel Wappenrock/Kriegsaxt an die Daten anpassen (B 1, Durchschlag 1, Wucht 1)
- [ ] Falsche Distanz: Angriff bis zur doppelten Reichweite vs. "maximale Reichweite", Malus auf Mindestwurf statt Würfel
- [ ] "Kampfrunde" einheitlich verwenden (ganze Runde vs. Zug eines Teilnehmers)
- [ ] Krits: welche Schutztypen sie aufhalten, Megakrit "ignoriert Rüstung"
- [ ] Grauen bei der Rast: wird der Zustand bei Misserfolg entfernt (horror) oder nicht (wounds)
- [ ] Sterbend bei "übersteigen" vs. 0 Herzen
- [ ] Tomahawk kann werfen, combat_de:230 sagt "ausschließlich Nahkampf"
- [ ] Wucht-Beispiel mit einer Waffe, die es gibt
- [ ] Schwere Proben +1 (rolls) vs. "+2 MW" in Rezepten und Gegenständen
- [ ] Etikette: Kommunikation (rolls_de:24) oder Darbietung (Seite)
- [ ] Thesis: magic verlangt sie, advancement nicht, und erklärt ist sie nirgends
- [ ] Reputation: Notation x/y vs. zwei Felder auf dem Bogen, pro Abenteuer oder pro Sitzung, Stufe 2 nach 4-7 Sitzungen
- [x] Explodierende Speicher: zwei Regeln in magic_de:213 und :301, eine wählen
- [ ] Nebeneffekte: "genau zwei Einsen" → mindestens
- [ ] Arkana bei der Rast: Verweis auf die Würfelregel in wounds
- [ ] Zauberschablonen: Sphäre +1 Arkana, Strahl, Eis, Beispiele "Linie" und "Säure", Name Zaubermodifikationen vs. Zauberschablonen
- [ ] Pantheon: vier oder fünf Formen der Anrufung, "Anrufung" doppelt belegt, Latein in phasesix
- [ ] Tirakan-Lore: Nähe der Götter, Dhas'Garyll, Herbarin, Nycalhu/Nycalha, Tesasiél/Tedasiél
- [ ] Brauen: Chemie, Alchemie und Medizin sind Wissen, Naturkunde hat jeder, "dauerhafter" Bonus für den nächsten Wurf, Patzer-Beispiel trifft den Brauer
- [ ] Brauschwierigkeit Mittel und Schwer neu einstellen (praktisch unmöglich, fast jeder Fehlschlag ein Patzer)
- [ ] Energieüberschuss: "über 10" vs. "10 oder mehr", Mindestwurf +Überschuss macht die Entladung sicher
- [ ] Einbauplätze: Kapitel, Seite und Anhang zählen verschieden, Begriffe vereinheitlichen
- [x] Verstecken bei der Verfolgung mit der Verborgenheit des Fahrzeugs neu formulieren
- [ ] Kabelpilot: "zusätzliche Aktion" für ein Fahrzeug ohne Aktionen, Drohne ohne Fahrer
- [ ] Tempo: fester Wert vs. aktuelle Geschwindigkeit
- [ ] Genauer Angriff bei Fahrzeugen (Ziel wählen) vs. Kampfkapitel
- [ ] Basisstress: Grauen bei "über" vs. Erreichen des Maximums, Start bei 0 vs. Wert der Abstammung
- [ ] Ergebnisse der Grauen-Tabelle als Zustände definieren, Dauer W6−Resistenz

### Kapitel: fehlende Erklärungen

- [ ] Durchschlag im Kampfkapitel erklären, kaputten Verweis "Wunden und Durchschlag" reparieren
- [ ] Rast-Mindestwurf in wounds
- [ ] Maximale Lebenspunkte / Maximale Wunden / Herzen vereinheitlichen, nicht fest 10
- [ ] Zustände aus dem Anhang: am Boden, gepackt, festgehalten, blind, Panik, Furcht, verflucht, verwirrt, betäubt, benommen, krank, Erschöpfung, K.O.
- [ ] Bewusstlos und Sterbend: was nach dem Stabilisieren passiert
- [ ] Brennend: Schaden, Wurf, Löschen
- [ ] Gesinnung: Skala, Startwert, "gegensätzlich"
- [ ] Wer beten darf (Schatten "Religiös"), Fertigkeit Religion, "Priesteraktionen"
- [x] Göttliches Wirken: niedere und höhere Fähigkeiten je Gottheit oder Regel für die Spielleitung
- [ ] Magie: Rituale, "fallengelassen", Gegenmagie, Werte von Variante und Typ, Einheit der Reichweite, Extremwerte wie Aevum
- [ ] Zuordnung Wissen → Fertigkeit veröffentlichen (Hacken in phasesix und nexus)
- [ ] Gegner: Parade, Ausweichen, Blitzreaktion, Gegnerarten, Fernkampfaktionen, "--" beim Stress
- [ ] Schatten: einheitlich definieren, im Anhang erkennbar machen
- [ ] Fahrzeuge: Halterungsart und Größe, wann Aufbauten passen, "Aufbauten" doppelt belegt
- [ ] Körpermodifikationen: Aktivieren vs. Benutzen, Ladungen auffüllen, Folgen beim Einbau, Generatoren mit Umgebungsabhängigkeit
- [ ] Rezepte: Oth und Stein, Ausbeute, Rezepte lernen, Braueffekte der Zutaten
- [ ] Würfel W3/W4, Schreibweise 1D6, Gewichtseinheit, Preis 0
- [ ] Abweichung beim Wurf: 2W6 → W12
- [ ] Werfen als Angriffsmodus, Standardreichweite 1 m für Nahkampfwaffen
- [ ] Kleinkram: Achtsamkeitsprobe, Waffenarm, Traumlande, Laufen-Aktion, Würfelfiguren, "4 Bonus"
- [ ] Erweiterungen und Epochen: "Tränke und Rezepte" in beiden Listen, Tirakan mit potions, "Nahe Zukunft", Moderne Zeit ab 2000, Legende für alle Symbole im Anhang

### Weltspezifisch

- [ ] nexus: eigener Zweig im Fahrzeugkapitel (keine Raumjäger, Kutschen, Reaktoren, Schilde)
- [ ] nexus: Abschnitt "Programme und ICE" ausblenden, Hacking-Regel auch für phasesix
- [ ] nexus: `\trans{book_title}` in introduction_de:8 und Überschrift :228
- [ ] tirakan: Brau-Kapitel mit Beispielen für Tirakan
- [ ] tirakan: Gewehre, schwere Waffen, Visiere, Sondervorrichtungen zeigen oder aus den Daten nehmen
- [ ] tirakan: Runenmagie in die Liste der Ursprünge oder streichen
- [ ] tirakan: "Asgoran" → Asgoraner, Ausdauer/Geschick sind Attribute, "Pub" in der Taverne
- [ ] sternlos: Einführung in die Welt (Sterne, WeKnow, Runner)
- [ ] sternlos: Magieschein-Klassen H, G, K, Sondergenehmigung und verbotene Schulen im Magiekapitel
- [ ] sternlos: Antriebe auch Muskelkraft
- [ ] phasesix: Echsenmagie in die Liste der Ursprünge
- [ ] create_de:206/:209/:212: Körpermodifikationen vom Startkapital steht doppelt
- [ ] Beispiel "Gelehrter" gibt es nicht in nexus und sternlos, Jamies Politik-Werte

### Templates im Anhang

- [ ] templates.tex: Modifikatoren nach Gruppen (Attribut, Fertigkeit, Wissen, Aspekt, Ursprung), `npc_only` filtern oder markieren
- [x] spells.tex: Form und Ritual drucken
- [x] spell_templates.tex: Label "Attribut:" vor Reichweite, Stärke, Aktionen, Arkana ersetzen
- [x] riot_gear.tex: Deckung der Schilde und Verborgenheit drucken
- [x] body_modifications.tex: mAh → mA, Label Energiebedarf
- [x] vehicle_machinery.tex: Halterungsgröße und Größenmodifikator unterscheiden
- [x] quirks.tex: Vorteil und Nachteil beschriften

### Daten auf der Website

- [ ] Weltfilter: sternlos-, Froeleikrfold- und Valken-Inhalte im phasesix-Buch, Tirakan-Lore in sternlos, "Historische Bibel" in tirakan
- [ ] Stress in tirakan und sternlos: Hexenkommissar "Verhör", "Aufmunterer", Schablonen Medium, Sanitäter, Fachkraft für Veranstaltungstechnik, Vertriebsleiter, Zauber "Letzter Blick"
- [ ] Flüche: "göttliches Wirken oder ein Segen" in sternlos
- [ ] Eigenheiten: zehn Phobien ohne Text, "Verfolgungsangst" abgeschnitten, "Wahn", "Ungläubig", "Angst vor Altertümern"
- [ ] "Psychic Paper" (nexus), AR-Werbung und AR-Sichten in nexus
- [ ] "Trank der Macht" R → N, "Starker Heiltrank" doppelte Zubereitungszeit, Nebelperle in Silberstücken
- [ ] Hexenmeister: Zitatquelle "Geralt von Riva - Gefunden auf: https://www.myzita..."
- [ ] "Malisgira" doppelt, "Mensch (Ursprünge)" kostet 1 Reputation
- [ ] "Durchschlag 0" als Effekt entfernen
- [ ] Export: Fertigkeit zum Benutzen von Gegenständen, im Kampf nutzbar, Würfelangabe, Braueffekte, `allows_wire_piloting`

### Beispiele

- [ ] Vollständige Charaktererschaffung je Welt
- [ ] Eine ganze Kampfrunde
- [ ] Zauber mit Schablonen Schritt für Schritt
- [ ] Körpermodifikationen (bisher gar keins)
- [ ] Horror (bisher gar keins)
- [ ] Kommentierter Gegnerblock, Gegner selbst bauen
- [ ] Pantheon: Geringe Bitte mit allen Modifikatoren
- [ ] Brauen mit einem Rezept aus dem Anhang, modern und Tirakan
- [ ] Durchschlag, Rückstoß, Ausweichen, Sterben und Stabilisieren, Rast, Verborgenheit, Fahrzeugstationen, Kabelpilot, Magieschein

### Antworten von phasesix.org: klare Aufgaben

Die Antworten mit Fundstellen im Code stehen in `~/projects/programming/python/phasesix/.claude-herdr/answers-rulebook-38-a.md` (Fragen 1-10) und `answers-rulebook-38-b.md` (11-20).

- [ ] Seite: `Foe.as_dict` um `"action_count": self.actions` ergänzen, plus API-Test. 104 von 369 Gegnern stehen heute falsch im Buch (37 mit 1, 62 mit 3, 4 mit 4, 1 mit 5 Aktionen)
- [ ] Kapitel: Zauberattribut kommt aus dem Zaubertyp (Tabelle ist aktuell, ein Attribut je Zauber ist nicht geplant), Tabelle ins Magiekapitel
- [ ] Kapitel: Zaubern und Magiekunde haben je ein Attribut (Willenskraft bzw. Charme). Die Seite hat nie "Willenskraft + Charme" gerechnet, bis 2024 war es der Durchschnitt, seit 12/2024 nur das erste Attribut
- [ ] Kapitel: Energiedefizit wie auf der Seite beschreiben (gierig in Prioritätsreihenfolge, entschieden am 28.11.2026), nicht "in umgekehrter Reihenfolge abschalten"
- [ ] Kapitel: Schablonen gibt es nur einmal je Charakter
- [ ] Seite: Kampf-Tab und PDF-Karte sagen bei Zielen noch −1 (Text von 2022), Buch sagt −2, dazu Genauer Angriff erwähnen (Sven bestätigt)
- [ ] Seite: Hocken setzt laut Kampf-Tab den Zustand "Hunkered", den es nicht gibt
- [ ] Seite: Deut steht auf 0.10, laut Wiki "Maße und Gewichte" ist 1 Gulden = 100 Deut, also 0.01 (Sven bestätigt, Admin-Daten)
- [ ] Seite: Gespeicherte Arkana auf das Maximum begrenzen oder im MCP-Dokument nur bei magischen Figuren zeigen ("Arcana: 3/0")
- [ ] Seite: Basisschutz bekommt einen eigenen Buchstaben statt "B" (kollidiert mit Blutungsschutz)
- [ ] Ravenkind (Item 220) ist als Kanon markiert und wurde 2024 von einem anderen Superuser-Konto angelegt, nicht von sven (Beschluss: löschen)

### Beschlüsse vom 29.11.2026

Abgehakt heißt: Kapitel bzw. Daten sind geändert, der Build steht noch aus. Teile, die auf der Seite noch fehlen oder noch nicht deployt sind, stehen beim Punkt.

Jeweils mit der Arbeit, die daraus folgt. Kapitel und Templates mache ich hier, Daten gehen an projekt-2070, Code und Erklärtexte der Seite an phasesix-orchestrator.

- [x] Ravenkind wird gelöscht (projekt-2070, geht nur im Admin, Sven bestätigt in der Session projekt-2070)
- [ ] Maximaler Stress gilt je Abstammung. Die Abstammungen von phasesix.org fehlen im Buch noch ganz, dafür einen Weg finden: Export der Lineage-Grundwerte (phasesix-orchestrator) und eine Darstellung im Anhang oder im Erschaffungskapitel (hier). create und horror sagen dann "laut Abstammung"
- [ ] Sternlos-Abstammungen bekommen 10 Wunden (erledigt). Einbauplätze: Designerkind und Gezeichnet wie Mensch (3/5/3/3), Android 4/6/4/4 und Grundenergie 5 (projekt-2070)
- [x] Widerstand: Treffer dieser Art werden halbiert, abgerundet. Schadensarten festlegen und in foes, combat und wounds beschreiben
- [x] Durchschlag gilt einmal je Angriff: in combat erklären, Text von Flächenschaden in den Daten angleichen (projekt-2070)
- [ ] Biolast wirkt auf der Seite: Ausdauer, Mindestwurf für Heilen, Rast und Zaubern, überladene Stellen zählen doppelt (phasesix-orchestrator, RB3 fertig). Nachtrag: der Rastwurf verliert nur über die Ausdauer Würfel, kein zusätzlicher Abzug an Rastwürfeln (Buch angepasst, Seite informiert)
- [ ] Desorientiert, Gelähmt und In der Hocke werden auf der Seite als Zustände angelegt (projekt-2070), Hocken-Text im Kampf-Tab passt dann wieder
- [ ] Zielen (−2 Krit-Grenze) und Genauer Angriff (−1 Mindestwurf) bleiben getrennte Aktionen, nicht in einem Angriff kombinierbar. Buch sagt das ausdrücklich, Seite übernimmt −2 und erwähnt den Genauen Angriff (phasesix-orchestrator)
- [x] Basisschutz wirkt wie Normalschutz (N), hält keine Krits auf, erneuert sich jede Runde. Buch (character, combat) und eigener Buchstabe auf der Seite (phasesix-orchestrator)
- [ ] Voraussetzungen von Schablonen werden abgeschafft (phasesix-orchestrator: TemplateRequirement entfernen, Hinweise im Entfernen-Dialog)
- [x] NSC-Schablonen werden im Anhang markiert gedruckt ("Nur für Nichtspielercharaktere"), Template und i18n
- [x] Meisterschaft ist nur eine Kennzeichnung für besonders starke Schablonen: Symbol im Anhang, ein Satz im Erschaffungskapitel
- [ ] Brauen: Zuschläge auf den eigenen Mindestwurf statt fester Mindestwürfe (Vorschlag: Einfach +0, Mittel +1, Schwer +2, Erfolge 1/2/3), dazu ein Wurf mit Wissen und Fertigkeit beim Brauen auf der Seite (phasesix-orchestrator)
- [ ] Gesinnung 0-100, die Seite begrenzt darauf. Gottheiten bekommen eine grobe Ausrichtung gut, neutral oder böse, gegensätzlich heißt gut gegen böse (Vorschlag: unter 33 und über 66). Buch, Seite (phasesix-orchestrator) und Daten der Gottheiten (projekt-2070)
- [ ] Weltfilter bleibt, die Daten werden bereinigt. Kandidatenliste von projekt-2070, entschieden am 29.11.:
  - [ ] sternlos: Flüche und Aevum ohne göttliches Wirken, Schwarzmagus erkennen ohne Gesinnung, Fantasy-Zutaten und 3 Tränke auf potions+tirakan (projekt-2070). Stress-Schablonen bleiben
  - [ ] nexus: nichts ändern, NEXUS ist eine Zeitreise-Welt, Sven denkt noch darüber nach
  - [ ] tirakan: Heilige Schrift, Hexenkommissar, Aufmunterer, 6 Kräuter, 3 Feuerwaffen-Modifikationen, Kinstarchel-Rohsekret, Kleriker, Rettungswurf, Gargoyle (projekt-2070)
  - [ ] phasesix: Froeleikrfold und Valken raus aus dem Export (phasesix-orchestrator), Dubletten Wunderheiler/Lesen lösen, Walther P99 ohne phasesix-Tag (projekt-2070)
- [ ] Waffen bekommen ein Feld Seltenheit (phasesix-orchestrator, RB1 fertig, Template druckt sie, wartet auf Deploy), projekt-2070 füllt die Werte, Anhang druckt sie
- [ ] Feuerstoß kann keine Krits verursachen, auch auf der Seite: Flag an AttackMode, Angriffswurf kennt den Modus (phasesix-orchestrator)
- [ ] Explodierende Speicher: die Regel bei den Nebeneffekten gilt, "Gefahren der Speicher" verweist darauf
- [x] Thesis wird gestrichen: Zauber lernt man zwischen Sitzungen mit Zauberpunkten
- [ ] Energieüberschuss: ab 10 mA wird gewürfelt, der Mindestwurf steigt um den Überschuss minus 9 (10 mA: +1). Buch und Seite (phasesix-orchestrator, SURPLUS_RISK_MA)

- [x] Gnadenstoß tötet ein wehrloses Ziel, wenn der Angriff mindestens einen Treffer erzielt. DE an EN angleichen, "schlafend" wird "bewusstlos"
- [x] Falsche Distanz nur für Fernkampf: bis zur doppelten Reichweite mit +2 auf den Mindestwurf, Nahkampf nur in Reichweite. gear spricht von "wirksamer Reichweite"
- [ ] Göttliches Wirken: allgemeine Regel mit einer Beispieltabelle je Stufe (niedere und höhere Wirken passend zum Wirkungsbereich der Gottheit), die Spielleitung entscheidet
- [ ] Zweites Referenzattribut von Fertigkeiten wird aus dem Modell entfernt (phasesix-orchestrator)
- [x] Begriffe: Kampfrunde = alle sind einmal dran, Zug = der eigene Abschnitt. Zustände wirken zu Beginn des eigenen Zuges, Rückstoß gilt je Zug. combat, wounds, character und Bogen durchgehen
- [x] Kabelpilot bekommt eine zusätzliche Aktion, die er nur für das Fahrzeug nutzen darf (Steuern, Waffen, Sensoren)
- [ ] Verstecken bei der Verfolgung ist ein vergleichender Wurf: Verfolger würfelt Wahrnehmung plus Verborgenheit des Fahrzeugs als Bonuswürfel, Fahrer Heimlichkeit oder Fahren
- [ ] Tempo: der Wert im Anhang ist das Höchsttempo, während der Fahrt gilt ein aktuelles Tempo von 0 bis zum Höchstwert, der Fahrer ändert es um 1 je Aktion. Fahrzeugbogen auf der Seite braucht dann ein Feld für das aktuelle Tempo (phasesix-orchestrator)
- [ ] Zustände aus dem Anhang: Am Boden, Gepackt und Blind werden neu definiert (wounds, Seite über projekt-2070), die übrigen Texte schreibt projekt-2070 auf vorhandene Zustände um (verwirrt → Desorientiert, betäubt und K.O. → Bewusstlos, Furcht und Panik → Geschockt, Erschöpfung usw.)
- [x] Gegner verteidigen sich mit Gewandtheit: Ausweichen, Parade (nur mit Nahkampfaktion) und Blitzreaktion, jeweils mit einer aufgehobenen Aktion wie Charaktere
- [ ] Wissen und Fertigkeit (Template fertig, wartet auf Deploy von RB1): Anhang druckt "Hacken (Mechanik) +1", der Export braucht dafür die Fertigkeit des Wissens (phasesix-orchestrator). Beispiel in rolls_*:24 korrigieren
- [x] Schatten ist jede ausgeschriebene Regel einer Schablone, create_*:63 an character_*:313 angleichen
- [x] Grauen-Tabelle: jedes Ergebnis wird auf einen Zustand mit Stufe abgebildet (Konfusion → Desorientiert, Schock → Geschockt, Blindheit → Blind ...) oder bekommt einen Satz Regel. Dauer W6 Stunden, Erfolge auf Resistenz verkürzen sie
- [x] Brennend: zu Beginn des Zuges so viele Treffer wie die Stufe, danach sinkt die Stufe um 1. Löschen kostet eine Aktion und entfernt den Zustand
- [ ] Abstammungen (Template fertig, wartet auf Deploy von RB1 und `./build -u -a`): jede Abstammungsschablone bekommt im Schablonen-Anhang ihre Grundwerte (Wunden, Stress, Ausweichen, Arkana, Einbauplätze, Energie, Sprachen, Kontakte, Schablonenpunkte). Export der Lineage-Werte (phasesix-orchestrator), dann Template und i18n
- [ ] Rezept-Einheiten erklären: Tirakan bekommt Maße und Gewichte im Buch (siehe "Masse und Gewichte" oben, Wiki-Seite mae-und-gewichte), allgemeine Rezepte bekommen metrische Einheiten (projekt-2070)
- [x] Name im ganzen Buch: Zaubermodifikationen (nicht Zauberschablonen)
- [x] Einbauplätze wie auf der Seite: sechs Stellen (Kopf, Torso, je Arm, je Bein), Werte laut Abstammung, mehrere Stellen im Anhang sind Alternativen, Überladung je Stelle
- [x] Runenmagie wird ein echter Ursprung in tirakan: Ursprung, Schablone und Zauber (projekt-2070), Kapitel listet sie
- [x] Gegenmagie ist nur ein Sammelbegriff für Zauber, die Zauber brechen (Lore), ein Satz im Magiekapitel
- [x] Sternlos bekommt eine kurze Welteinführung in der Einleitung (2-3 Seiten aus dem Wiki: OWL, Bürgerwert und Sterne, Konzerne, Magie und MÜV, der Krieg, Runner). Entwurf, Sven liest gegen
- [ ] Zaubermodifikationen dürfen Arkana kosten (Sphäre +1 bleibt), Strahl (Form) und Eis (Affinität) werden angelegt (projekt-2070)
- [x] Tirakan-Pantheon: Widersprüche in der Lore, ich lege je Fall Fassungen vor, Sven wählt
- [x] Rituale sind lange Zauber außerhalb des Kampfes (Minuten bis Stunden statt Aktionen, mehrere Zaubernde legen Erfolge zusammen), Anhang druckt "Ritual"
- [x] Reputation steht in zwei Feldern (Reputation und freie Reputation) wie auf Bogen und Seite, advancement wird angepasst
- [x] Gleichstand bei der Initiative: Schnelligkeit, dann Geschick, dann Zufall. Seite wird angepasst (phasesix-orchestrator, RB7 fertig, nicht deployt)
- [x] Ladungen von Körpermodifikationen füllen sich bei jeder Rast auf, außer die Modifikation sagt etwas anderes
- [x] Gegenstände: Fertigkeit oder Attribut zum Benutzen, im Kampf nutzbar, Würfelangabe und Braueffekte kommen in den Anhang (items.tex fertig, Benutzung und Würfel erscheinen schon, Braueffekte nach Deploy von RB7)
- [x] Erschöpfung wird ein Zustand mit Wert: je Punkt ein Würfel weniger auf körperliche Würfe, kein Rettungswurf, jede Rast −1, 8 Stunden Schlaf entfernen ihn. Kapitel und Bogen (hier), Status auf der Seite und Datentexte (projekt-2070). Weitere sinnvolle Stellen suchen
- [x] Feste Dauern bei Zuständen: nennt die Ursache eine Dauer, gilt sie statt des Rettungswurfs (wounds)
- [x] Erschöpfung zusätzlich bei Gewaltmarsch, Schlafmangel, Ritualen über eine Stunde, Verfolgungsjagden, langen Fahrten und beim Crash eines Kabelpiloten
- [x] Deutsches Buch einheitlich mit "Spielleiterin"
- [x] Packen, Umstoßen, Am Boden und Gepackt wirken nicht auf Schwärme
- [x] `\wbif` setzt keine Leerzeichen mehr (utils/worldbook.tex), AGENTS.md angepasst
- [ ] Zustandsbegriffe auch in Zaubern, Schablonen, Eigenheiten und Körpermodifikationen umstellen, festgebissen/umschlungen/gefesselt → Gepackt (projekt-2070)
- [x] Explodierende Würfel auf der Seite prüfen (RB7: nur W6 mit einer 6 explodiert): dice.py lässt jeden Würfel bei Vielfachen von 6 explodieren, auch W12 und W20 (phasesix-orchestrator)

## Waffen-Keywords

Stand 17.11.2026: Die Daten enthalten 17 Keywords an Waffen und Waffenmodifikationen. Der Anhang druckt nur Name und Wert, der Beschreibungstext aus der API steht nicht im Buch. Für jedes Keyword unten ist offen, ob es ersetzt oder in `gear_*.tex` beschrieben wird.

### Fehlt in den Regeln

- [ ] Panzerbrechend / Armor Breaker (Panzerbrecher): liegt sehr nah an Wucht, durch Wucht ersetzen?
- [ ] Genauigkeit / Accuracy (Mondschattenbogen, Armbrust-Eisen-Visier, Hartholzgriff, Holo Visier, Leuchtspurmunition, Sturmlicht): der Datentext verweist auf das Zielen auf eine Körperzone, diese Regel gibt es im Buch nicht
- [x] Giftkanal / Poison Notch (Giftdolch, Modifikationen Giftkanal und Giftpfeile): in `gear_*.tex` beschrieben (Vergiftet in der Stärke des aufgetragenen Giftes), Giftdolch bekommt auf der Website Vergiftet
- [ ] Kegel / Cone (Flammenwerfer, Wert 45)
- [ ] Flächenschaden / Splash Damage (Explosive Pfeile, +2): hat auch in den Daten keinen Beschreibungstext
- [ ] Kritische Treffer / Critical Hits (2x Visier, -1): kritische Treffer sind erklärt, aber nicht, was der Wert an einer Waffe verändert

### Name weicht vom Regeltext ab

- [x] Vorbereitung / Preparation heißt auf der Website jetzt wie im Kapitel "Aktionen zum Bereitmachen" / "Actions to ready"
- [x] Rückstosskontrolle heißt auf der Website und im Kapitel jetzt "Rückstoßkompensation" (englisch Recoil Compensation)

### Daten auf der Website

- [x] Wucht / Force steht im Regeltext (`combat_*.tex`, `gear_*.tex`), fehlt aber als Keyword in den Daten (Stand 29.11.2026: in den Daten aller Welten vorhanden)
- [x] Tippfehler "Kapaziät" statt "Kapazität"
- [ ] Vierfacharmbrust hat auch in Tirakan Rückstoßkompensation 1, das Tirakan-Buch blendet Rückstoß aber aus

### Bereits beschrieben

Schadenspotential, Durchschlag, Verborgenheit, Reichweite, Kapazität, Nachladeaktionen (`gear_*.tex`), dazu Blutend, Brennend und Geschockt (`gear_*.tex` und `wounds_*.tex`).
