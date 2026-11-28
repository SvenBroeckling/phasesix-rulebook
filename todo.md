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

## Waffen-Keywords

Stand 17.11.2026: Die Daten enthalten 17 Keywords an Waffen und Waffenmodifikationen. Der Anhang druckt nur Name und Wert, der Beschreibungstext aus der API steht nicht im Buch. Für jedes Keyword unten ist offen, ob es ersetzt oder in `gear_*.tex` beschrieben wird.

### Fehlt in den Regeln

- [ ] Panzerbrechend / Armor Breaker (Panzerbrecher): liegt sehr nah an Wucht, durch Wucht ersetzen?
- [ ] Genauigkeit / Accuracy (Mondschattenbogen, Armbrust-Eisen-Visier, Hartholzgriff, Holo Visier, Leuchtspurmunition, Sturmlicht): der Datentext verweist auf das Zielen auf eine Körperzone, diese Regel gibt es im Buch nicht
- [ ] Giftkanal / Poison Notch (Giftdolch, Modifikationen Giftkanal und Giftpfeile): die Regeln kennen nur den Zustand "Vergiftet X"
- [ ] Kegel / Cone (Flammenwerfer, Wert 45)
- [ ] Flächenschaden / Splash Damage (Explosive Pfeile, +2): hat auch in den Daten keinen Beschreibungstext
- [ ] Kritische Treffer / Critical Hits (2x Visier, -1): kritische Treffer sind erklärt, aber nicht, was der Wert an einer Waffe verändert

### Name weicht vom Regeltext ab

- [ ] Vorbereitung / Preparation heißt im Kapitel "Aktionen zum Bereitmachen" / "Actions to ready"
- [ ] Rückstosskontrolle heißt im Kapitel "Rückstosskompensation" (englisch stimmt es überein: Recoil Compensation)

### Daten auf der Website

- [ ] Wucht / Force steht im Regeltext (`combat_*.tex`, `gear_*.tex`), fehlt aber als Keyword in den Daten
- [ ] Tippfehler "Kapaziät" statt "Kapazität"
- [ ] Vierfacharmbrust hat auch in Tirakan Rückstosskontrolle 1, das Tirakan-Buch blendet Rückstoss aber aus

### Bereits beschrieben

Schadenspotential, Durchschlag, Verborgenheit, Reichweite, Kapazität, Nachladeaktionen (`gear_*.tex`), dazu Blutend, Brennend und Geschockt (`gear_*.tex` und `wounds_*.tex`).
