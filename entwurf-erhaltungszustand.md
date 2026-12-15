# Entwurf: Zustand von Waffen und Rüstung

Stand 06.12.2026, noch nicht in `chapters/gear_de.tex` und `chapters/gear_en.tex` eingetragen und nicht gebaut. Der Abschnitt soll jeweils vor `\section{Währung}` bzw. `\section{Currency}` stehen.

Offene Frage an Sven: Bleibt es bei "Zustand"/"Condition", wie in der Oberfläche der Plattform, oder heißt es "Erhaltungszustand"/"state of repair"? "Zustand" kollidiert mit den Zuständen des Charakters (Blutend, Brennend). Mit dem neuen Begriff müssten Überschrift, Index und Fließtext angepasst werden, sinnvollerweise auch das Label auf der Plattform.

## Deutsch

```latex
\section{Zustand von Waffen und Rüstung}
\index{Ausrüstung!Zustand}\index{Zustand!von Ausrüstung}
\label{sec:gear-condition}

Auf der Plattform \href{\trans{book_website}}{\trans{book_website}} hat jede Waffe und jedes Rüstungsteil eines Charakters einen Zustand in Prozent. Neue Ausrüstung beginnt bei 100\,\%, und die Schaltflächen ``Schaden'' und ``Reparieren'' auf dem Charakterbogen senken oder heben den Wert um 10, höchstens bis 100\,\% und nicht unter 0\,\%. Der Zustand ändert keinen Wert: Würfel, Schaden, Schutz und Belastung bleiben gleich, auch bei 0\,\%.

Der Zustand ist eine Notiz für die Spielleiterin. Sie legt fest, wann ein Gegenstand Schaden nimmt, etwa wenn ein Schwert auf Stein schlägt oder Säure eine Rüstung zerfrisst, welche Folgen ein schlechter Zustand hat und was eine Reparatur kostet. Eine Waffe mit 0\,\% kann sie zum Beispiel für unbrauchbar erklären, bis jemand sie repariert. Eine feste Regel dafür gibt es nicht.

Mit den Zuständen des Charakters wie \textit{Blutend} oder \textit{Brennend} (siehe \cref{ch:wounds}) hat der Zustand der Ausrüstung nichts zu tun. Er ist auch vom Schutzpool getrennt: Ausgegebener Schutz senkt den Zustand nicht, und eine Reparatur füllt den Schutzpool nicht auf.\wbif{phasesix,nexus,sternlos}{ Fahrzeuge haben keinen Zustand in Prozent, sondern ihre Struktur und eigene Schadensregeln (siehe \cref{ch:vehicles}).}{} Auf dem Charakterbogen zum Ausdrucken gibt es kein Feld dafür, man notiert ihn bei Bedarf in der Spalte Notizen.
```

## Englisch

```latex
\section{Condition of weapons and armour}
\index{Equipment!condition}\index{Condition!of equipment}
\label{sec:gear-condition}

On the platform \href{\trans{book_website}}{\trans{book_website}}, every weapon and every piece of armour a character owns has a condition, given as a percentage. New equipment starts at 100\,\%, and the buttons ``Damage'' and ``Repair'' on the character sheet lower or raise the value by 10, up to 100\,\% and not below 0\,\%. The condition changes no value: dice, damage, protection and encumbrance stay the same, even at 0\,\%.

The condition is a note for the GM. The GM decides when an item takes damage, for example when a sword strikes stone or acid eats into a piece of armour, what a poor condition does and what a repair costs. A weapon at 0\,\% might be useless until someone repairs it. There is no fixed rule for this.

The condition of equipment has nothing to do with a character's conditions such as \textit{Bleeding} or \textit{Burning} (see \cref{ch:wounds}). It is also separate from the protection pool: spent protection does not lower the condition, and a repair does not refill the protection pool.\wbif{phasesix,nexus,sternlos}{ Vehicles have no condition in percent. They have their structure and their own damage rules (see \cref{ch:vehicles}).}{} The printed character sheet has no field for it, so note it in the Notes column if you need it.
```

## Build-Protokoll (Stand 06.12.2026 20:28)

Sequenzieller Build aller 16 Varianten nach dem zweiten Anhanglauf, je Variante `uv run ./build -i ID -l LANG -m MEDIA`. Der Lauf schreibt weiter nach `/tmp/claude-1000/s/459643860453/scratchpad/seq-build.log`. Ist das Scratchpad weg, stehen die LaTeX-Logs der einzelnen Varianten in `logs/` (prüfen mit `grep -l '^! ' logs/*.lualatex-3.log logs/charactersheet_*.lualatex-2.log`).

```
== nexus de online 19:16:49
Building character sheet: 1/1 done [0:32]
Building main document: 1/1 done [6:36]
== nexus de print 19:23:58
Building character sheet: 1/1 done [0:07]
Building main document: 1/1 done [9:16]
== nexus en online 19:33:23
Building character sheet: 1/1 done [1:20]
Building main document: 1/1 done [18:10]
== nexus en print 19:52:56
Building character sheet: 1/1 done [1:12]
Building main document: 1/1 done [12:22]
== tirakan de online 20:06:34
Building character sheet: 1/1 done [1:23]
Building main document: 1/1 done [9:32]
== tirakan de print 20:17:31
Building character sheet: 1/1 done [0:13]
Building main document: 1/1 done [3:50]
== tirakan en online 20:21:35
Building character sheet: 1/1 done [0:22]
Building main document: 1/1 done [6:09]
== tirakan en print 20:28:08
```
