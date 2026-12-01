# TODOs

## Generell

- [x] Titelseite fonts größer machen, Abstände (Titel 60 pt, Untertitel 22 pt, 29.11.)
- [x] Charakterbogen ins PDF
- [x] Pantheon tirakan: Ausrichtung (gut, neutral, böse) bei jeder Gottheit im Kapitel nennen, die Werte stehen jetzt auf der Seite
- [x] combat_en: "wrong distance" (:148) und "Incorrect distance" (Überschrift :276) vereinheitlichen
- [x] Arkana, Stress usw. auch im Charakterkapitel (character_*.tex) beschreiben? create_*.tex nennt sie schon als Startwerte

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

- [x] Alle Anhänge: Epochen stehen jetzt bei Zaubern, Zaubermodifikationen, Gegnern und Rezepten. Offen: Körpermodifikationen (Export der Erweiterungen, phasesix-orchestrator). Eigenheiten haben auf der Seite keine Erweiterungen (Körpermodifikationen seit RB10)
- [x] Weapons: Descriptions fehlen
- [x] Weapons: Formatierung (Keywords, etc.) (gestrichen, unklar)
- [x] Spells: is_ritual hat keine Bedeutung in den Regeln (siehe Beschlüsse)
- [x] Riot Gear: Beschreibungen fehlen
- [x] Riot Gear: Protection typen in die chapterbechreibung
- [x] Schablonen: Zitat fehlt noch bei Alchemistischer Adept, Apothecarius, Giftmelker, Laborarius und Rezept-Hehler (Sven: keine neuen Zitate)
- [x] Generell: API Homebrew raus
- [x] Foes: Beschreibungen
- [x] Foes: Mehr foes (erledigt, inzwischen gibt es viele)
- [x] Zaubermodifikationen: Kraftvoller Zauber hat noch keinen Beschreibungstext
- [x] Waffenmodifikationen: Beschreibungen

## Prüfung vom 29.11.2026

Einzelheiten, Fundstellen und Zitate stehen in `pruefung-2026-11-29.md`.

### Sofort

- [x] "Heiliges Symbol von Ravenkind" (tirakan, phasesix) ist aus D&D "Curse of Strahd" übersetzt: auf der Seite löschen oder neu schreiben (siehe Beschlüsse)
- [x] Erste Hilfe: `wounds_en.tex` (nur Boosts) an die deutsche Fassung angleichen (heilt die Hälfte der Erfolge)
- [x] Energiebilanz Körpermodifikationen: Bedingung "Summe 0 oder größer" passt nicht zum Vorzeichen im Anhang (Verbraucher positiv, Erzeuger negativ)
- [x] Gegner: `Foe.as_dict` exportiert die Aktionen nicht, alle Gegner stehen mit 2 Aktionen im Buch (Template liest schon `action_count`)
- [x] Widerstände: "Physikalischer Schaden" macht etwa 47 Gegner unverwundbar, Schadensarten und die Wirkung eines Widerstands auf 1-Wunden-Treffer festlegen (siehe Beschlüsse)
- [x] Deutscher Charakterbogen: Namen von Attributen und Fertigkeiten an Buch und Seite angleichen (Wachsamkeit, Stärke, Widerstand, Mut, Schusswaffen, Nachforschung, Zauberwirken, Geschichte, Auftreten, Täuschung, Überzeugung)
- [x] Zaubern und Magiekunde: Attribute in `magic_*.tex` an Charakterkapitel und Seite angleichen (Willenskraft bzw. Charme)
- [x] Zauberattribut: Tabelle Schule → Attribut ins Magiekapitel, oder Attribut je Zauber im Anhang drucken

### Booleans im Anhang

- [x] Schablonen: Zauberursprünge stehen als "Nekrologie True" in der Modifikatortabelle (96-mal). Ursprünge ohne True/False darstellen, etwa als "Ursprung: Nekrologie" (`appendix/templates/templates.tex`)
- [x] Zauber: "Konzentration" ist fest auf "Ja/Nein" geschrieben, im englischen Buch steht "Needs concentration: Nein" (`appendix/templates/spells.tex`). Über `\trans` übersetzen
- [x] Alle Templates auf weitere Booleans prüfen, die roh oder gar nicht gedruckt werden: `is_ritual`, `npc_only`, `is_mastery` (Filter `value` in `build` gibt Booleans als Ja/Nein aus, Ritual im Zauberkopf, Meisterschaft und NSC als Zeile unter dem Schablonennamen)

### Kapitel: Widersprüche

- [x] nexus: zweite Zeile "Attribut: Charme" unter Heimlichkeit (`character_de.tex:142` steht außerhalb des `\wbif`)
- [x] Prosa zu Untersuchen (Logik) und Einschüchtern (Willenskraft) in `character_*.tex` an die "Attribut:"-Zeilen angleichen
- [x] Mindestwurf nicht nur durch "Meisterliche Präsenz" (auch "Gesegnet", Abstammung)
- [x] Angeborener Schutz: auch aus Schablonen (Eisenhaut, Kampferprobt, Borkenhaut), Schutztyp nennen, im Kampfkapitel erklären (siehe Beschlüsse)
- [x] Ausweichen: Abstammung oder Schablonen, "Geschicklichkeit" → Geschick, Waffen haben keine Belastung, Belastung oder Behinderung
- [x] Zielen (−2 Krit-Grenze) und Genauer Angriff (−1 Mindestwurf) zusammenführen, Seite sagt −1
- [x] Aktion stehlen: deutsche Fassung wirkungslos, englische übernehmen
- [x] Gnadenstoß: DE sterbend, EN dead, "schlafend" definieren oder streichen (siehe Beschlüsse)
- [x] Tirakan-Beispiel Wappenrock/Kriegsaxt an die Daten anpassen (B 1, Durchschlag 1, Wucht 1)
- [x] Falsche Distanz: Angriff bis zur doppelten Reichweite vs. "maximale Reichweite", Malus auf Mindestwurf statt Würfel (siehe Beschlüsse)
- [x] "Kampfrunde" einheitlich verwenden (ganze Runde vs. Zug eines Teilnehmers) (siehe Beschlüsse)
- [x] Krits: welche Schutztypen sie aufhalten, Megakrit "ignoriert Rüstung"
- [x] Grauen bei der Rast: wird der Zustand bei Misserfolg entfernt (horror) oder nicht (wounds)
- [x] Sterbend bei "übersteigen" vs. 0 Herzen
- [x] Tomahawk kann werfen, combat_de:230 sagt "ausschließlich Nahkampf"
- [x] Wucht-Beispiel mit einer Waffe, die es gibt
- [x] Schwere Proben sind +1 (rolls), "Nebel von Thenon" schreibt als Gegenstand und als Rezept noch "schwere Proben (+2 MW)". Datentext anpassen (projekt-2070)
- [x] Etikette: Kommunikation (rolls_de:24) oder Darbietung (Seite) (siehe Beschlüsse)
- [x] Thesis: magic verlangt sie, advancement nicht, und erklärt ist sie nirgends (siehe Beschlüsse)
- [x] Reputation: Notation x/y vs. zwei Felder auf dem Bogen, pro Abenteuer oder pro Sitzung, Stufe 2 nach 4-7 Sitzungen (siehe Beschlüsse)
- [x] Explodierende Speicher: zwei Regeln in magic_de:213 und :301, eine wählen
- [x] Nebeneffekte: "genau zwei Einsen" → mindestens
- [x] Arkana bei der Rast: Verweis auf die Würfelregel in wounds
- [x] Zauberschablonen: Sphäre +1 Arkana, Strahl, Eis, Beispiele "Linie" und "Säure", Name Zaubermodifikationen vs. Zauberschablonen (siehe Beschlüsse)
- [x] Pantheon: In phasesix geschieht die Anrufung noch auf Latein, obwohl das Kapitel irdische Glaubensformen ausspart. Bleibt das so? (alte Sakralsprache)
- [x] Tirakan-Lore: Nycalhu und die Erzdämonin Nycalha sind leicht zu verwechseln. Umbenennen oder so lassen? (Sven: so lassen)
- [x] Brauen: Chemie, Alchemie und Medizin sind Wissen, Naturkunde hat jeder, "dauerhafter" Bonus für den nächsten Wurf, Patzer-Beispiel trifft den Brauer
- [x] Brauschwierigkeit Mittel und Schwer neu einstellen (praktisch unmöglich, fast jeder Fehlschlag ein Patzer) (siehe Beschlüsse)
- [x] Energieüberschuss: "über 10" vs. "10 oder mehr", Mindestwurf +Überschuss macht die Entladung sicher (siehe Beschlüsse)
- [x] Einbauplätze: Kapitel, Seite und Anhang zählen verschieden, Begriffe vereinheitlichen (siehe Beschlüsse)
- [x] Verstecken bei der Verfolgung mit der Verborgenheit des Fahrzeugs neu formulieren
- [x] Kabelpilot: "zusätzliche Aktion" für ein Fahrzeug ohne Aktionen, Drohne ohne Fahrer (siehe Beschlüsse)
- [x] Tempo: fester Wert vs. aktuelle Geschwindigkeit (siehe Beschlüsse)
- [x] Genauer Angriff bei Fahrzeugen (Ziel wählen) vs. Kampfkapitel
- [x] Basisstress: Grauen bei "über" vs. Erreichen des Maximums, Start bei 0 vs. Wert der Abstammung
- [x] Ergebnisse der Grauen-Tabelle als Zustände definieren, Dauer W6−Resistenz (siehe Beschlüsse)

### Kapitel: fehlende Erklärungen

- [x] Durchschlag im Kampfkapitel erklären, kaputten Verweis "Wunden und Durchschlag" reparieren
- [x] Rast-Mindestwurf in wounds
- [x] Maximale Lebenspunkte / Maximale Wunden / Herzen vereinheitlichen, nicht fest 10
- [x] Zustände aus dem Anhang: am Boden, gepackt, festgehalten, blind, Panik, Furcht, verflucht, verwirrt, betäubt, benommen, krank, Erschöpfung, K.O. (siehe Beschlüsse)
- [x] Bewusstlos und Sterbend: was nach dem Stabilisieren passiert
- [x] Brennend: Schaden, Wurf, Löschen (siehe Beschlüsse)
- [x] Gesinnung: Skala, Startwert, "gegensätzlich" (siehe Beschlüsse)
- [x] Die Fertigkeit Religion wird nirgends gewürfelt
- [x] Göttliches Wirken: niedere und höhere Fähigkeiten je Gottheit oder Regel für die Spielleitung
- [x] Magie: die Werte von Variante (Arkana, Natur, Geist ...) erklären, Extremwerte wie Aevum (1000 Arkana) prüfen
- [x] Zuordnung Wissen → Fertigkeit veröffentlichen (Hacken in phasesix und nexus) (siehe Beschlüsse)
- [x] Gegner: Fernkampfaktionen haben im Block keine Reichweite, Standardregel oder Datenfeld?
- [x] Schatten: einheitlich definieren, im Anhang erkennbar machen (siehe Beschlüsse)
- [x] Fahrzeuge: Halterungsart und Größe, wann Aufbauten passen, "Aufbauten" doppelt belegt
- [x] Körpermodifikationen: Generatoren, die von Licht oder Wärme abhängen (Solarkopfhaut, Thermoelektrischer Generator, Quantenpunkt-Solarzelle), haben einen festen Energiewert. Es fehlt eine Regel für die Umgebung (Sven: fester Wert bleibt)
- [x] Rezepte: wie man ein Rezept lernt (Oth und Stein in den allgemeinen Rezepten siehe Beschlüsse)
- [x] Würfel W3, W4, W12 und W20 und die Schreibweise 1D6 im Kapitel Proben erklären oder in den Daten vereinheitlichen, rolls sagt noch, alle Würfel hätten sechs Seiten
- [x] Abweichung beim Wurf: 2W6 → W12
- [x] Werfen als Angriffsmodus, Standardreichweite 1 m für Nahkampfwaffen
- [x] Kleinkram: "Waffenarm" beim Entwaffnen (combat), das Buch kennt keine Trefferzonen
- [x] Erweiterungen und Epochen: "Tränke und Rezepte" in beiden Listen, Tirakan mit potions, "Nahe Zukunft", Moderne Zeit ab 2000, Legende für alle Symbole im Anhang

### Weltspezifisch

- [x] nexus: eigener Zweig im Fahrzeugkapitel (keine Raumjäger, Kutschen, Reaktoren, Schilde)
- [x] nexus: Abschnitt "Programme und ICE" ausblenden, Hacking-Regel auch für phasesix
- [x] nexus: `\trans{book_title}` in introduction_de:8 und Überschrift :228
- [x] tirakan: Brau-Kapitel mit Beispielen für Tirakan
- [x] tirakan: Gewehre, schwere Waffen, Visiere, Sondervorrichtungen zeigen oder aus den Daten nehmen
- [x] tirakan: Runenmagie in die Liste der Ursprünge oder streichen (siehe Beschlüsse)
- [x] tirakan: "Asgoran" → Asgoraner, Ausdauer/Geschick sind Attribute, "Pub" in der Taverne
- [x] sternlos: Einführung in die Welt (Sterne, WeKnow, Runner) (siehe Beschlüsse)
- [x] sternlos: Magieschein-Klassen H, G, K, Sondergenehmigung und verbotene Schulen im Magiekapitel
- [x] sternlos: Antriebe auch Muskelkraft
- [x] phasesix: Echsenmagie in die Liste der Ursprünge
- [x] create_de:206/:209/:212: Körpermodifikationen vom Startkapital steht doppelt
- [x] Beispiel "Gelehrter" gibt es nicht in nexus und sternlos, Jamies Politik-Werte

### Templates im Anhang

- [x] templates.tex: Modifikatoren nach Gruppen ordnen (Attribut, Fertigkeit, Wissen, Aspekt), damit Fertigkeit und Wissen unterscheidbar sind
- [x] spells.tex: Form und Ritual drucken
- [x] spell_templates.tex: Label "Attribut:" vor Reichweite, Stärke, Aktionen, Arkana ersetzen
- [x] riot_gear.tex: Deckung der Schilde und Verborgenheit drucken
- [x] body_modifications.tex: mAh → mA, Label Energiebedarf
- [x] vehicle_machinery.tex: Halterungsgröße und Größenmodifikator unterscheiden
- [x] quirks.tex: Vorteil und Nachteil beschriften

### Daten auf der Website

- [x] Weltfilter: sternlos-, Froeleikrfold- und Valken-Inhalte im phasesix-Buch, Tirakan-Lore in sternlos, "Historische Bibel" in tirakan (siehe Beschlüsse)
- [x] Stress in tirakan und sternlos: Hexenkommissar "Verhör", "Aufmunterer", Schablonen Medium, Sanitäter, Fachkraft für Veranstaltungstechnik, Vertriebsleiter, Zauber "Letzter Blick" (siehe Beschlüsse)
- [x] Flüche: "göttliches Wirken oder ein Segen" in sternlos (siehe Beschlüsse)
- [x] Eigenheiten: "Verfolgungsangst" bricht noch mitten im Satz ab (erledigt und deployt 29.11.)
- [x] "Psychic Paper" (nexus), AR-Werbung und AR-Sichten in nexus (siehe Beschlüsse, Psychic Paper ist gelöscht)
- [x] "Trank der Macht" R → N, "Starker Heiltrank" doppelte Zubereitungszeit, Nebelperle in Silberstücken
- [x] Hexenmeister: Zitatquelle "Geralt von Riva - Gefunden auf: https://www.myzita..."
- [x] "Malisgira" doppelt, "Mensch (Ursprünge)" kostet 1 Reputation
- [x] "Durchschlag 0" als Effekt entfernen (erledigt und deployt 29.11.)
- [x] Export: `allows_wire_piloting` fehlt noch, damit der Anhang zeigt, wer Kabelpilot sein darf (Benutzung, Kampf, Würfel und Braueffekte stehen schon im Anhang)

### Beispiele

- [x] Vollständige Charaktererschaffung je Welt
- [x] Eine ganze Kampfrunde
- [x] Zauber mit Schablonen Schritt für Schritt
- [x] Körpermodifikationen: ein ganzes Beispiel mit Datenbuchse, Cyberarm und Generator (bisher nur das Energiedefizit)
- [x] Horror: ein echtes Beispiel mit Stresstest, Grauen-Wurf und Rast (bisher nur der Stresswert des Spectre)
- [x] Kommentierter Gegnerblock, Gegner selbst bauen
- [x] Pantheon: Geringe Bitte mit allen Modifikatoren
- [x] Brauen mit einem Rezept aus dem Anhang, modern und Tirakan
- [x] Rückstoß, Ausweichen, Sterben und Stabilisieren, Rast, Verborgenheit, Fahrzeugstationen, Kabelpilot, Magieschein (Durchschlag hat jetzt ein Beispiel)

### Antworten von phasesix.org: klare Aufgaben

Die Antworten mit Fundstellen im Code stehen in `~/projects/programming/python/phasesix/.claude-herdr/answers-rulebook-38-a.md` (Fragen 1-10) und `answers-rulebook-38-b.md` (11-20).

- [x] Seite: `Foe.as_dict` um `"action_count": self.actions` ergänzen, plus API-Test. 104 von 369 Gegnern stehen heute falsch im Buch (37 mit 1, 62 mit 3, 4 mit 4, 1 mit 5 Aktionen)
- [x] Kapitel: Zauberattribut kommt aus dem Zaubertyp (Tabelle ist aktuell, ein Attribut je Zauber ist nicht geplant), Tabelle ins Magiekapitel
- [x] Kapitel: Zaubern und Magiekunde haben je ein Attribut (Willenskraft bzw. Charme). Die Seite hat nie "Willenskraft + Charme" gerechnet, bis 2024 war es der Durchschnitt, seit 12/2024 nur das erste Attribut
- [x] Kapitel: Energiedefizit wie auf der Seite beschreiben (gierig in Prioritätsreihenfolge, entschieden am 28.11.2026), nicht "in umgekehrter Reihenfolge abschalten"
- [x] Kapitel: Schablonen gibt es nur einmal je Charakter
- [x] Seite: Kampf-Tab und PDF-Karte sagen bei Zielen noch −1 (Text von 2022), Buch sagt −2, dazu Genauer Angriff erwähnen (Sven bestätigt) (siehe Beschlüsse)
- [x] Seite: Hocken setzt laut Kampf-Tab den Zustand "Hunkered", den es nicht gibt (siehe Beschlüsse)
- [x] Seite: Deut steht auf 0.10, laut Wiki "Maße und Gewichte" ist 1 Gulden = 100 Deut, also 0.01 (Sven bestätigt, Admin-Daten) (erledigt und deployt 29.11.)
- [x] Seite: Gespeicherte Arkana auf das Maximum begrenzen oder im MCP-Dokument nur bei magischen Figuren zeigen ("Arcana: 3/0") (erledigt und deployt 29.11.)
- [x] Seite: Basisschutz bekommt einen eigenen Buchstaben statt "B" (kollidiert mit Blutungsschutz) (siehe Beschlüsse)
- [x] Ravenkind (Item 220) ist als Kanon markiert und wurde 2024 von einem anderen Superuser-Konto angelegt, nicht von sven (Beschluss: löschen) (siehe Beschlüsse)

### Beschlüsse vom 29.11.2026

Abgehakt heißt: Kapitel bzw. Daten sind geändert, der Build steht noch aus. Teile, die auf der Seite noch fehlen oder noch nicht deployt sind, stehen beim Punkt.

Jeweils mit der Arbeit, die daraus folgt. Kapitel und Templates mache ich hier, Daten gehen an phasesix-coordinator, der sie an phasesix-data weitergibt, Code und Erklärtexte der Seite an phasesix-orchestrator.

- [x] Ravenkind wird gelöscht (projekt-2070, geht nur im Admin, Sven bestätigt in der Session projekt-2070)
- [x] Maximaler Stress gilt je Abstammung. Die Abstammungen von phasesix.org fehlen im Buch noch ganz, dafür einen Weg finden: Export der Lineage-Grundwerte (phasesix-orchestrator) und eine Darstellung im Anhang oder im Erschaffungskapitel (hier). create und horror sagen dann "laut Abstammung"
- [x] Sternlos-Abstammungen bekommen 10 Wunden (erledigt). Einbauplätze: Designerkind und Gezeichnet wie Mensch (3/5/3/3), Android 4/6/4/4 und Grundenergie 5 (projekt-2070)
- [x] Widerstand: Treffer dieser Art werden halbiert, abgerundet. Schadensarten festlegen und in foes, combat und wounds beschreiben
- [x] Durchschlag gilt einmal je Angriff: in combat erklären, Text von Flächenschaden in den Daten angleichen (projekt-2070)
- [x] Biolast: Buch ist angepasst (der Rastwurf verliert nur über die Ausdauer Würfel). Auf der Seite wirkt sie erst nach dem Deploy von RB3: Ausdauer, Mindestwurf für Heilen, Rast und Zaubern, überladene Stellen zählen doppelt (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Desorientiert, Gelähmt und In der Hocke werden auf der Seite als Zustände angelegt (projekt-2070), Hocken-Text im Kampf-Tab passt dann wieder
- [x] Zielen (−2 Krit-Grenze) und Genauer Angriff (−1 Mindestwurf) bleiben getrennte Aktionen, das Buch sagt das. Offen: Kampf-Tab und PDF-Karte der Seite übernehmen −2 und erwähnen den Genauen Angriff (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Basisschutz wirkt wie Normalschutz (N), hält keine Krits auf, erneuert sich jede Runde. Buch (character, combat) und eigener Buchstabe auf der Seite (phasesix-orchestrator)
- [x] Voraussetzungen von Schablonen werden abgeschafft (phasesix-orchestrator: TemplateRequirement entfernen, Hinweise im Entfernen-Dialog) (erledigt und deployt 29.11.)
- [x] NSC-Schablonen werden im Anhang markiert gedruckt ("Nur für Nichtspielercharaktere"), Template und i18n
- [x] Meisterschaft ist nur eine Kennzeichnung für besonders starke Schablonen: Symbol im Anhang, ein Satz im Erschaffungskapitel
- [x] Brauen: Das Buch hat die Zuschläge auf den eigenen Mindestwurf (Einfach +0, Mittel +1, Schwer +2, Erfolge 1/2/3). Offen: Die Seite würfelt beim Brauen mit Wissen und Fertigkeit (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Gesinnung 0-100 mit Ausrichtung gut, neutral oder böse steht im Buch. Offen: Die Seite begrenzt auf 0-100 (phasesix-orchestrator), die Gottheiten bekommen ihre Ausrichtung in den Daten (projekt-2070) (erledigt und deployt 29.11.)
- [x] Weltfilter bleibt, die Daten werden bereinigt. Kandidatenliste von projekt-2070, entschieden am 29.11.:
  - [x] sternlos: Flüche und Aevum ohne göttliches Wirken, Schwarzmagus erkennen ohne Gesinnung, Fantasy-Zutaten und 3 Tränke auf potions+tirakan (projekt-2070). Stress-Schablonen bleiben
  - [x] nexus: nichts ändern (Sven: Zeitreise wird zu komplex, bleibt wie es ist)
  - [x] tirakan: Heilige Schrift (noch mit irdischen Epochen), 6 Kräuter, Kinstarchel-Rohsekret und Gargoyle (projekt-2070). Hexenkommissar, Aufmunterer, Feuerwaffen-Modifikationen, Kleriker und Rettungswurf sind erledigt (erledigt und deployt 29.11.)
  - [x] phasesix: Froeleikrfold und Valken raus aus dem Export (phasesix-orchestrator), Dubletten Wunderheiler/Lesen lösen, Walther P99 ohne phasesix-Tag (projekt-2070)
- [x] Waffen bekommen ein Feld Seltenheit. Feld und Template sind fertig, der Anhang druckt sie. Offen: projekt-2070 füllt die Werte (bisher stehen alle Waffen auf Gewöhnlich) (erledigt und deployt 29.11.)
- [x] Feuerstoß kann keine Krits verursachen, das Buch sagt das. Offen auf der Seite: Flag an AttackMode, Angriffswurf kennt den Modus (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Explodierende Speicher: die Regel bei den Nebeneffekten gilt, "Gefahren der Speicher" verweist darauf
- [x] Thesis wird gestrichen: Zauber lernt man zwischen Sitzungen mit Zauberpunkten
- [x] Energieüberschuss: ab 10 mA wird gewürfelt, der Mindestwurf steigt um den Überschuss minus 9 (10 mA: +1). Buch fertig, Seite offen (phasesix-orchestrator, SURPLUS_RISK_MA) (erledigt und deployt 29.11.)

- [x] Gnadenstoß tötet ein wehrloses Ziel, wenn der Angriff mindestens einen Treffer erzielt. DE an EN angleichen, "schlafend" wird "bewusstlos"
- [x] Falsche Distanz nur für Fernkampf: bis zur doppelten Reichweite mit +2 auf den Mindestwurf, Nahkampf nur in Reichweite. gear spricht von "wirksamer Reichweite"
- [x] Göttliches Wirken: allgemeine Regel mit einer Beispieltabelle je Stufe (niedere und höhere Wirken passend zum Wirkungsbereich der Gottheit), die Spielleitung entscheidet
- [x] Zweites Referenzattribut von Fertigkeiten wird aus dem Modell entfernt (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Begriffe: Kampfrunde = alle sind einmal dran, Zug = der eigene Abschnitt. Zustände wirken zu Beginn des eigenen Zuges, Rückstoß gilt je Zug. combat, wounds, character und Bogen durchgehen
- [x] Kabelpilot bekommt eine zusätzliche Aktion, die er nur für das Fahrzeug nutzen darf (Steuern, Waffen, Sensoren)
- [x] Verstecken bei der Verfolgung ist ein vergleichender Wurf: Verfolger würfelt Wahrnehmung plus Verborgenheit des Fahrzeugs als Bonuswürfel, Fahrer Heimlichkeit oder Fahren
- [x] Tempo: Buch und Bogen trennen Höchsttempo und aktuelles Tempo. Offen: Der Fahrzeugbogen auf der Seite braucht ein Feld für das aktuelle Tempo (phasesix-orchestrator) (erledigt und deployt 29.11.)
- [x] Zustände aus dem Anhang: Am Boden, Gepackt und Blind stehen in wounds und auf der Seite. Offen: Die übrigen Datentexte schreibt projekt-2070 auf vorhandene Zustände um (verwirrt → Desorientiert, betäubt und K.O. → Bewusstlos, Furcht und Panik → Geschockt, Erschöpfung usw.) (erledigt und deployt 29.11.)
- [x] Gegner verteidigen sich mit Gewandtheit: Ausweichen, Parade (nur mit Nahkampfaktion) und Blitzreaktion, jeweils mit einer aufgehobenen Aktion wie Charaktere
- [x] Wissen und Fertigkeit (Template fertig, wartet auf Deploy von RB1): Anhang druckt "Hacken (Mechanik) +1", der Export braucht dafür die Fertigkeit des Wissens (phasesix-orchestrator). Beispiel in rolls_*:24 korrigieren
- [x] Schatten ist jede ausgeschriebene Regel einer Schablone, create_*:63 an character_*:313 angleichen
- [x] Grauen-Tabelle: jedes Ergebnis wird auf einen Zustand mit Stufe abgebildet (Konfusion → Desorientiert, Schock → Geschockt, Blindheit → Blind ...) oder bekommt einen Satz Regel. Dauer W6 Stunden, Erfolge auf Resistenz verkürzen sie
- [x] Brennend: zu Beginn des Zuges so viele Treffer wie die Stufe, danach sinkt die Stufe um 1. Löschen kostet eine Aktion und entfernt den Zustand
- [x] Abstammungen (Template fertig, wartet auf Deploy von RB1 und `./build -u -a`): jede Abstammungsschablone bekommt im Schablonen-Anhang ihre Grundwerte (Wunden, Stress, Ausweichen, Arkana, Einbauplätze, Energie, Sprachen, Kontakte, Schablonenpunkte). Export der Lineage-Werte (phasesix-orchestrator), dann Template und i18n
- [x] Rezept-Einheiten: Tirakan hat Maße und Gewichte jetzt im Brau-Kapitel. Das phasesix-Buch druckt die Tirakan-Rezepte mit Oth und Stein (171-mal), erklärt die Einheiten aber nur in tirakan. Offen: Die allgemeinen Rezepte bekommen metrische Einheiten statt Oth und Stein (projekt-2070)
- [x] Name im ganzen Buch: Zaubermodifikationen (nicht Zauberschablonen)
- [x] Einbauplätze wie auf der Seite: sechs Stellen (Kopf, Torso, je Arm, je Bein), Werte laut Abstammung, mehrere Stellen im Anhang sind Alternativen, Überladung je Stelle
- [x] Runenmagie wird ein echter Ursprung in tirakan: Ursprung, Schablone und Zauber (projekt-2070), Kapitel listet sie
- [x] Gegenmagie ist nur ein Sammelbegriff für Zauber, die Zauber brechen (Lore), ein Satz im Magiekapitel
- [x] Sternlos bekommt eine kurze Welteinführung in der Einleitung (2-3 Seiten aus dem Wiki: OWL, Bürgerwert und Sterne, Konzerne, Magie und MÜV, der Krieg, Runner). Entwurf, Sven liest gegen
- [x] Zaubermodifikationen dürfen Arkana kosten (Sphäre +1 bleibt), Strahl (Form) und Eis (Affinität) werden angelegt (projekt-2070)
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
- [x] Zustandsbegriffe auch in Zaubern, Schablonen, Eigenheiten und Körpermodifikationen umstellen, festgebissen/umschlungen/gefesselt → Gepackt (projekt-2070) (erledigt und deployt 29.11.)
- [x] Explodierende Würfel auf der Seite prüfen (RB7: nur W6 mit einer 6 explodiert): dice.py lässt jeden Würfel bei Vielfachen von 6 explodieren, auch W12 und W20 (phasesix-orchestrator)

## Waffen-Keywords

Stand 17.11.2026: Die Daten enthalten 17 Keywords an Waffen und Waffenmodifikationen. Der Anhang druckt nur Name und Wert, der Beschreibungstext aus der API steht nicht im Buch. Für jedes Keyword unten ist offen, ob es ersetzt oder in `gear_*.tex` beschrieben wird.

### Fehlt in den Regeln

- [x] Panzerbrechend / Armor Breaker (Panzerbrecher): liegt sehr nah an Wucht, durch Wucht ersetzen? (durch Wucht ersetzt)
- [x] Genauigkeit / Accuracy (Mondschattenbogen, Armbrust-Eisen-Visier, Hartholzgriff, Holo Visier, Leuchtspurmunition, Sturmlicht): der Datentext verweist auf das Zielen auf eine Körperzone, diese Regel gibt es im Buch nicht
- [x] Giftkanal / Poison Notch (Giftdolch, Modifikationen Giftkanal und Giftpfeile): in `gear_*.tex` beschrieben (Vergiftet in der Stärke des aufgetragenen Giftes), Giftdolch bekommt auf der Website Vergiftet
- [x] Kegel / Cone (Flammenwerfer, Wert 45)
- [x] Flächenschaden / Splash Damage (Explosive Pfeile, +2): hat auch in den Daten keinen Beschreibungstext
- [x] Kritische Treffer / Critical Hits (2x Visier, -1): kritische Treffer sind erklärt, aber nicht, was der Wert an einer Waffe verändert

### Name weicht vom Regeltext ab

- [x] Vorbereitung / Preparation heißt auf der Website jetzt wie im Kapitel "Aktionen zum Bereitmachen" / "Actions to ready"
- [x] Rückstosskontrolle heißt auf der Website und im Kapitel jetzt "Rückstoßkompensation" (englisch Recoil Compensation)

### Daten auf der Website

- [x] Wucht / Force steht im Regeltext (`combat_*.tex`, `gear_*.tex`), fehlt aber als Keyword in den Daten (Stand 29.11.2026: in den Daten aller Welten vorhanden)
- [x] Tippfehler "Kapaziät" statt "Kapazität"
- [x] Vierfacharmbrust hat auch in Tirakan Rückstoßkompensation 1, das Tirakan-Buch blendet Rückstoß aber aus

### Bereits beschrieben

Schadenspotential, Durchschlag, Verborgenheit, Reichweite, Kapazität, Nachladeaktionen (`gear_*.tex`), dazu Blutend, Brennend und Geschockt (`gear_*.tex` und `wounds_*.tex`).

### Nachträge vom 29.11.2026 (Abend)

- [x] Steuern: Wissen + Fahren (Luftfahrt, Seefahrt, in phasesix Astronomie für Raumschiffe), fliegende Drohnen zählen als Luftfahrzeuge, Bodenfahrzeuge mit Fahrzeuge (Fahren) oder Fahren ohne Malus
- [x] Englisch: "game master (GM)" beim ersten Vorkommen, sonst GM
- [x] Kabelpilot schießt: +2 nur auf den Schuss
- [x] Stabilisieren heilt die Hälfte der Erfolge, Mengenwürfel explodieren nicht, Initiative schon, gleiche Zustände addieren sich
- [x] Beispiele in allen Kapiteln geschrieben, nachgerechnet und lange Beispiele aufgeteilt
- [x] NEXUS als Zeitreise-Welt (Sven: zu komplex, wird nicht verfolgt): AR-Begriffe, ICE und Cyberdeck im nexus-Anhang, Smartlink, Fahrzeugkapitel (England 1982), NEXUS Ursprünge ohne eigenes Buch
