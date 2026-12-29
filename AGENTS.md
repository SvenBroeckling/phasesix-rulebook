# AGENTS.md

Guidance for coding agents working in this repository. `CLAUDE.md` only imports this file, so this is the single place to edit.

## Project

LaTeX sources for the rulebooks of the RPG system [phasesix.org](https://phasesix.org). A single source tree produces a separate PDF for each combination of **world book**, **language** (`de`, `en`) and **media** (`online`, `print`). Each combination also gets its own character sheet. Every world book has its own title, fonts, colours, heading style, background and chapter images, and set of chapters and appendices.

| id | Title (de / en) | Website | Fonts (body / titles) |
|---|---|---|---|
| `phasesix` | Phase Six | phasesix.org | EB Garamond / Oxanium |
| `nexus` | Die Abenteuer des NEXUS / The Adventures of Division V of the NEXUS | division-v.de | EB Garamond / Oxanium |
| `tirakan` | Tirakans Reiche / Realms of Tirakan | tirakans-reiche.de | EB Garamond / Metamorphous |
| `sternlos` | Sternlos | sternlos.de | EB Garamond / Oxanium |

`phasesix` is the generic system book and contains everything. The others leave out what does not fit their setting. Sternlos (formerly Projekt 2070) is a Europe of 2070 with the extensions core, nearfuture, project2070, bodymod, vehicles and magic:

| Content | phasesix | nexus | tirakan | sternlos |
|---|---|---|---|---|
| Core chapters: introduction, character, create, rolls, combat, foes, gear, wounds, advancement | yes | yes | yes | yes |
| Chapter magic | yes | no | yes | yes |
| Chapters brewing, pantheon | yes | no | yes | no |
| Chapters body_modifications, vehicles | yes | yes | no | yes |
| Chapter horror | yes | yes | no | no |
| Appendix: templates, weapons, weapon_modifications, riot_gear, items, foes | yes | yes | yes | yes |
| Appendix: spells, spell_templates | yes | no | yes | yes |
| Appendix: recipes | yes | no | yes | no |
| Appendix: body_modifications | yes | yes | no | yes |
| Appendix: vehicles (with vehicle_machinery in the same chapter) | yes | yes | no | yes |
| Appendix: quirks | yes | yes | no | no |

The character sheet follows the same split: page "Magic & Faith" in phasesix and tirakan, "Body & Mind" in phasesix and nexus, "Magic & Body" in sternlos, "Vehicles & Drones" everywhere except tirakan. Stress exists only with horror, so tirakan and sternlos have no stress rules or stress values.

Repository language: code, comments, commit messages and these docs are English. Rule text exists in German and English. `todo.md` and `phasesix-rulebook-log.md` are the author's German notes on open content work.

## Commands

The build is driven by the Python script `./build`, run with `uv` (Python 3.12). The script itself runs on the host and starts `lualatex` and `texindy` in a podman or docker container, so TeX Live does not have to be installed. There are no tests and no linter. `black` is a dependency and is the formatter for `build`.

```shell
uv sync                                          # install deps
uv run ./build                                   # build everything (3 worlds × 2 langs × 2 media, rulebooks + character sheets)
uv run ./build -i phasesix -l de -m online       # quickest full build (rulebook + character sheet) — use this to verify changes
uv run ./build -i "phasesix tirakan" -l de       # multiple values are space-separated in ONE quoted arg
uv run ./build -c -i tirakan -l de -m online     # character sheet only
uv run ./build --press -i sternlos -l de -m print   # files for the printing company → output/press/
uv run ./build -p ...                            # open results in firefox afterwards
uv run ./build -e docker ...                     # TeX engine: podman, docker or local (default: the first one available)
uv run ./build -u                                # fetch appendix JSON from phasesix.org API → appendix/json/
uv run ./build -a                                # re-render appendix/latex/*.tex from JSON via Jinja2
uv run ./build -u -a -d                          # -d: use http://localhost:8000 instead of phasesix.org (also for --publish)
uv run ./build --publish -i phasesix -l de       # upload the existing online rulebook and character sheet from output/, no LaTeX run (-m is ignored)
```

- `-u`, `-a` and `--publish` (short `-o`) do nothing unless `API_KEY` is set in `.env` (see `.env.example`). `-a` also needs `appendix/json/`, which is gitignored and only created by `-u`.
- `--publish` uploads whatever is in `output/` to `/api/upload_rulebook`. It goes to the live site and is visible to players, so run it only when asked, and build first if the PDFs might be stale.
- Outputs are `output/{id}_{lang}_{media}.pdf` and `output/charactersheet_{id}_{lang}_{media}.pdf`. `output/` and `logs/` are gitignored.
- `--press` (short `-r`) needs the medium `print`. After the rulebook it writes two PDF/X-4 files in CMYK (ISO Coated v2) per variant: `output/press/{id}_{lang}_content.pdf`, the book block, and `output/press/{id}_{lang}_cover.pdf`, the hardcover jacket from `cover.tex`. See "Print files" below.
- With every online rulebook, `sections.py` writes `output/{id}_{lang}_online.sections.json` for the search on phasesix.org: title, level, path, page and text of every heading in the chapters, without the appendices, the licence and the index. The titles come from the `.toc`, the texts from the finished PDF. `--publish` sends the file in the same request as the PDF, and the platform rejects it when its `pdf_sha256` belongs to another PDF. This step needs `pdfinfo` and `pdftotext` (poppler-utils) on the host, they are not in the container.
- A wrong separator in `-i/-l/-m` is not rejected. `-l de,en` builds a bogus variant named `…_de,en_…`.
- LaTeX runs in `nonstopmode`, so a broken document still runs to the end. `./build` shows one status line per job (stage, current page, elapsed time; one printed line per change when stdout is not a terminal). A job is marked failed when no PDF was written or the last pass's log contains LaTeX errors (`! ` lines), but the exit code stays 0. Two builds running at the same time overwrite each other's files in `logs/` and `output/`. To dig into a failure, check `logs/{jobname}.lualatex-N.log` (and `logs/{jobname}.texindy.log` for the index). `grep -l '^! ' logs/*.log` lists the logs with LaTeX errors.
- All variants are compiled in parallel (one `lualatex` process per variant). Use `-i/-l/-m` to limit this while iterating.
- Job workers in `build` take `(job, report)`. `report(stage, detail)` updates the status line, and raising `JobFailed(message)` marks the job as failed. Any other exception is shown as a failure and re-raised after all jobs have finished.
- The container uses the image `TEX_IMAGE` in `build` (`docker.io/texlive/texlive:latest`), which is pulled on the first build (several GB) and not updated after that. For a newer TeX Live run `podman pull docker.io/texlive/texlive:latest`. One container named `phasesix-rulebook-{pid}` runs per build, without network access and with the project mounted under its host path. It ends with the script, also when the script is killed. `-e local` uses the `lualatex` and `texindy` on the PATH instead.
- The build also runs on gerion, which has more CPU and memory. Copy the working tree to a directory of its own there (not into the checkout), build, and copy the PDFs back. Set `UV_PYTHON=3.13`, because Python 3.12 is not installed there:
  `rsync -a --delete --exclude .git --exclude .env --exclude .venv --exclude output --exclude logs ./ sven@gerion:.cache/phasesix-rulebook-build/`, then `ssh sven@gerion 'cd ~/.cache/phasesix-rulebook-build && UV_PYTHON=3.13 uv run ./build -m online'`
- To run LaTeX by hand, pass the variant after the file name, in the same form the build script uses. Without a local TeX Live, put `podman run --rm --security-opt label=disable -v "$PWD:$PWD" -w "$PWD" docker.io/texlive/texlive` in front:
  `lualatex --output-directory=logs --jobname=nexus_en_online main-online.tex --identifier=nexus --lang=en`
- Rulebook pipeline: `lualatex` pass 1 → `texindy` (`german-duden`/`english`) → passes 2 and 3 (the final pass puts the index into the front TOC). The character sheet takes 2 passes.

## Layout

```
build                   build script (Python, run with uv)
sections.py             section list of an online book for the search, used by build
main-online.tex         entry point, one-sided, chapters start on any page
main-print.tex          entry point, two-sided, chapters start on right-hand pages, 3 mm bleed
cover.tex               hardcover jacket: back cover, spine and front cover on one page
document-body.tex       preamble, title page, ordered list of chapters and appendices
chapters/               {name}_{de,en}.tex, hand-written rule text
sheets/                 charactersheet.tex and its building blocks (sheet-components.tex)
utils/                  i18n, world book switch, fonts, colours, headings, chapter page, title page
appendix/templates/     Jinja2 templates, one per object type
appendix/json/          API dumps (gitignored)
appendix/latex/         rendered appendices (generated, committed)
images/                 {world}-title.jpg, {world}-cover.jpg, {world}-background.jpg, chapters/{world}-{key}.jpg
                        appendix/{obj}/{name}.png, downloaded by ./build -u
fonts/                  bundled TTF fonts, loaded by path
icc/                    colour profile for --press (gitignored, downloaded on first use)
```

## Architecture

### Variant selection through Lua (`utils/i18n.tex`, `utils/worldbook.tex`)

LuaLaTeX reads `--lang=` and `--identifier=` from the process `arg` table inside `luacode*` blocks. They set the Lua globals `LANG` and `world_book.identifier` (defaults: `en`, `phasesix`). Every variant difference comes from these TeX macros:

- `\lang` expands to `de` or `en`. It is used to pick files: `chapters/combat_\lang`.
- `\wbidentifier` expands to the world id. It is used for files and images: `images/\wbidentifier-title.png`, `appendix/latex/weapons_\wbidentifier_\lang`.
- `\wbif{world}{then}{else}` is a world-book conditional. `world` can be a comma-separated list (`\wbif{phasesix,nexus}{...}{}`). It is used in chapter prose, `document-body.tex` (which chapters and appendices are included), `utils/colors.tex`, `utils/fonts.tex`, `utils/headings.tex` and the character sheet. Note that `\wbif{nexus}{}{X}` means "X in every world except nexus", so it also applies to every world added later. Prefer an explicit list for new code.
- `\wbif` adds no space of its own, but it is not expandable. In running text, put the space inside the branch (`Abenteuer\wbif{phasesix}{ auf der Erde}{} geben`), and write punctuation directly after the call (`…Arzt\wbif{phasesix}{ oder durch einen Zauber}{}.`). Do not use it inside a `tikzpicture` or an `\edef`. Set a macro with `\gdef` in the branch beforehand and use that (see `\sheetbgtrim` in `sheets/charactersheet.tex`).
- `\trans{key}` looks up the key in the Lua table `i18n_data` (in `utils/i18n.tex`). It checks the active world's dataset (`book_title`, `book_subtitle`, `book_website`) first and then falls back to `i18n_data.all`. A missing key renders as `UNDEFINED_I18N_KEY:'key'` in the PDF. New appendix labels go into `all` with both `en` and `de`.
- babel, cleveref and csquotes are set up from `LANG` through `get_babel_lang_name()`.

`utils/i18n.tex` has to be loaded before `utils/worldbook.tex`, because worldbook reads `i18n_data`. The same load order is used in `document-body.tex` and `sheets/charactersheet.tex`.

### Document assembly

- `main-online.tex` sets `open=any, oneside` and `main-print.tex` sets `open=right` (two-sided). Both set `MEDIA` in Lua and `\input{document-body.tex}`, which holds the preamble, title page and the ordered list of `\includecontent{...}` chapters and appendices.
- Order in the book: title page, credits (`chapters/credits_\lang`, a plain `\input` without chapter page), TOC, chapters, appendices, license chapter, index.
- `\mediaonline{online only}{print only}` picks content by media. Both entry points define it before they include `document-body.tex`. It is used at the end of the book, where the print version is filled up with empty pages to a multiple of four.
- The rulebook embeds the finished sheet PDF (`output/charactersheet_{id}_{lang}_{media}.pdf`) as full pages at the end of the Character chapter, through `\charactersheetpages` (`utils/charactersheetpages.tex`). `./build` builds the sheets first. If you run `lualatex` by hand, build the sheet first, or the book will show a "not found" note instead.

### Print files

The target is the A4 hardcover of [online-druck.biz](https://www.online-druck.biz/buecher-hardcover.html): glued binding, 135 g/m² coated matt paper, straight spine, printed in colour throughout. `--paper 115` and `--binding sewn` select the other variants whose spine width is known.

- `\pagebleed` is 3 mm in `main-print.tex` and 0 mm in `main-online.tex`. It enlarges the page on every side. Full-page images fill the whole page, so size them with `\paperwidth` and `\paperheight`. Anything placed at a fixed distance from the page edge has to add `\pagebleed`. The trimmed A4 page is stored as TrimBox.
- The page count is filled up to a multiple of four, because the configurator rejects anything else for the sewn binding. With glued binding and 135 g/m² it charges about three times as much for 296, 364, 412 and 432 pages and gives a wider spine, so `document-body.tex` adds four more empty pages there. Only some page counts were checked, so there may be more of these.
- `cover.tex` is 470 mm plus the spine wide and 341 mm high: two boards of 216x303 mm, the spine between them and 19 mm to fold in on every side. The formulas were fitted for 296 to 700 pages, so check shorter books with particular care. `spine_width()` in `build` calculates the spine from the page count with the values in `SPINE_FORMULAS`, so it changes with every new page. Compare it with the spine width the configurator shows for the actual order. Keep text and logos 10 mm away from the edges of the boards and 2 mm from the edges of the spine.
- The back cover shows the subtitle, the text from `chapters/blurb_{lang}.tex`, a QR code, the web address and the licence. The books have no ISBN, the white field for its bar code is commented out in `cover.tex`. A new world book needs a text there and an image `images/{world}-cover.jpg`.
- `images/{world}-cover.jpg` (341 mm high at 300 dpi, 500 mm wide, 515 mm for phasesix with its thicker spine) continues the title image to the left across spine and back cover. `cover.tex` anchors it on the right, so the front stays in place when the spine changes, and enlarges it if it is too narrow. The back is already darkened in the file, and the 40 % black layer is added on top.
- Body text (`primarytext`) is defined as gray, so that it is printed with black ink only. Colours in RGB become four-colour mixes, which is wrong for small text. Links are dark in print for the same reason and coloured online (`\hypersetup` in `document-body.tex`).

### Look and feel (`utils/`)

- `colors.tex` defines the same colour names for every world: `primarytext`, `examplecolor`, `quotecolor`, `linkcolor`, `urlcolor`, `headingcolor`, `headingaccent`. A new colour has to be defined in all three `\wbif` blocks.
- `fonts.tex` loads the fonts from `fonts/` by path. `\titlefont` is Oxanium, or Metamorphous in tirakan. Metamorphous has no bold face.
- `headings.tex` draws a world-specific plate behind `\section`, `\subsection` and `\subsubsection` by redefining KOMA's `\sectionlinesformat` (`\hd@section` etc. per world). Content files just use the normal sectioning commands. The character sheet reuses the `\hd@...` shapes for its panel titles.
- Full-page book images (chapter images and titles) are stored in the largest size FLUX renders cleanly, 2592x3488 (about 300 dpi on A4), as JPEG with quality 92. The page backgrounds are enlarged to about 270 dpi on A4 and carry a matching density (108 or 126 dpi), because the character sheet crops them in units of the original pixels. Images with transparency, such as cut-out figures, stay PNG. The file name is given without an extension in LaTeX. If both exist, the `.png` wins, so delete it when you add the `.jpg`. `images/{world}-image-prompts.md` records how the images were made.
- `pagefit.tex` makes the text area of single chapters a few lines higher, so that their last lines do not stand alone on an almost empty page. The list is kept by hand per world and file. Online and print break the pages the same way, so one entry serves both. After a data pull or a longer change to a chapter, check the last page of each chapter and adapt the list.
- `chapterpage.tex` defines `\worldchapter`, `titlepage.tex` the title page. `document-body.tex` puts `images/{world}-background.jpg` behind every page and the page number on a small plate at the bottom outer corner (`\pagenumberplate`), 8 mm from the trimmed edge. It alternates in print and is always on the right online. The text margins are `\textsidemargin`, `\texttopmargin` and `\textbottommargin`. Tirakan and nexus need wider ones, because their backgrounds reach further into the page. The text of a chapter starts on the back of its chapter image. The appendices are set smaller than the chapters (after `\appendix`).

### Chapters

Chapters live in `chapters/{name}_{de,en}.tex`. They always come in pairs with the same structure, and a content change should normally be made in both languages. The conventions, as used throughout:

- A chapter starts with `\worldchapter[short]{Title}{imagekey}`, followed by `\index{...}` and `\label{ch:...}`. `\worldchapter` renders a full-page image from `images/chapters/{world}-{imagekey}`, a `.jpg` or, for images not yet converted, a `.png`. That image must exist for every world that includes the chapter.
- The image key is not always the file name: `gear_*` uses `equipment`, `body_modifications_*` uses `bodymodifications`. Appendix keys are `appendix-{name}`, written without underscores. The recipes appendix reuses `brewing`.
- The body is wrapped in `\begin{multicols}{2}`.
- Every `\section` and `\subsection` gets an `\index{...}` entry (sub-entries as `\index{Kampfrunde!Ablauf}`) and, if it is referenced, a label. Label prefixes are `ch:`, `sec:`, `subsec:` and `fig:`, the names are English in both languages, and references use `\cref`.
- Examples go into `\begin{pexample}[Beispiel]` (`[Example]` in English), quotes with an author into `\begin{pquote}{author}`. Both are defined in `utils/environments.tex` and use the world's `examplecolor` and `quotecolor`.
- Game terms are set in `\textit{...}`. Quotation marks in the prose are written TeX-style, with two backticks to open and two apostrophes to close, in both languages.
- World-specific wording and examples sit in `\wbif` blocks next to each other, one per world.
- `denseitemize` (defined in `document-body.tex`) is a compact bullet list.

### Character sheet (`sheets/`)

- `sheets/charactersheet.tex` is a standalone `scrartcl` that reuses the same utils. It switches language inline with `\tr{en}{de}`, not with `\trans` (which also works there, for keys that exist in `i18n_data`).
- Pages: 1 character, 2 combat and gear, 3 magic and faith (not in nexus), 4 body and mind (not in tirakan). The module pages follow the chapters included in `document-body.tex`, so change both together.
- The visual building blocks are in `sheets/sheet-components.tex`: `sheetpanel`, `\SheetHeader`, `\LabelLine`, `\WriteLines`, `\ValueBox`, `\BigValue`, `\StatRow`, `\CheckItem`, `\IconTrack`, `\ShieldTrack`, `\BoxTrack`, `\SheetTable`.
- The write-in elements carry invisible hyperref form fields, named in angle brackets (`\LabelLine<name>{...}`, `\SheetTable<weapons>{...}`). Repeating elements number their fields from 1: `\WriteLines<quirks>` and `\ShieldTrack<protection>` create `quirks-1 … quirks-n`, `\SheetTable<weapons>` creates `weapons-{row}-{column}`.- phasesix.org fills these fields by name with a character's values (`apps/characters/sheet_pdf.py` in the phasesix repo), so keep the names stable and use hyphens, not underscores (hyperref drops `_`). The fields have no border or background, so the printed sheet looks the same.

### Appendix pipeline

Data on phasesix.org → `./build -u` → `appendix/json/{obj}_{world}_{lang}.json` → `./build -a` renders `appendix/templates/{obj}.tex` → `appendix/latex/{obj}_{world}_{lang}.tex` (committed).

- **`appendix/latex/*.tex` is generated. Edit `appendix/templates/` instead.** You need the JSON and an API key to regenerate the output.
- The Jinja2 templates use custom delimiters so they do not clash with LaTeX braces: `<% %>` for blocks, `<< >>` for variables and `<# #>` for comments. The context variable is `categories`, a list of categories, each with its `objects`.
- The layout of the appendix is compact, to keep the page count down. Its building blocks are in `utils/appendix.tex` (LaTeX) and `appendix/templates/_macros.tex` (Jinja2):
  - Weapons, armour, weapon modifications, items and spell modifications are full-width tables (`appendixtables`, one `longtable` per category), with a legend of the short column titles on top. Keywords are matched to columns by their name, in German and English.
  - Templates, foes, vehicles and machinery start with `\compacthead`. Lineages keep the heading plate and their image, with the values beside the figure (`figurevalues`, `sidevalues`). Vehicles, foes and lineages show their main values as a row of tiles (`valuepanel`).
  - Spells carry a seal in the colour of their variant. `\spellvariant` maps the variant's id on phasesix.org to colour and icon.
- The descriptions of weapons, armour, weapon modifications and items are not printed, only their rules. These come from the field `rules`. `./build -a` warns about entries whose English rules are the same as the German ones, because the site may fall back to German.
- Free text from the API goes through the `markdown_to_latex` filter in `build`. It converts headings, bullet lists (`* ` or `- `, as `denseitemize`) and bold/italic/strike/code to LaTeX, escapes LaTeX special characters and removes every `"`.
- The list of object types is `APPENDIX_OBJECTS` in `build`. `APPENDIX_WORLDS` limits some objects to certain worlds (e.g. `recipes` only for tirakan and phasesix). `API_WORLDS` maps a book id to the site's world filter (`sternlos` → `?world=project2070`); the filter returns every object that carries at least one of the world's extensions. Which appendices appear in each book is decided separately by the `\wbif` blocks in `document-body.tex`.
- Lineage variants: a template carries `variant_of` (`{"id", "name"}` of its lineage, or null) and the lineage's base values under `lineage`. The `lineage_groups` filter in `build` groups the variants of a lineage, and `templates.tex` prints the lineage once with its rules (`lineage.rules`, Markdown or null) and base values, and the variants below it as `\subsubsection*`. A lineage whose only variant has the same name is printed as a single template.
- Appendix images: `APPENDIX_IMAGES` in `build` lists which object types show images in which books (templates in sternlos, tirakan and nexus). `./build -u` downloads them, shrinks them to 532 pixels wide (45 mm at 300 dpi) and writes `images/appendix/{obj}/{name}.png`, which is committed. The `image_path` filter returns the file, or nothing if the book shows no images or the file is missing. Images that are gone from the site are not deleted.
- Character templates have a fixed order: title, mastery or NPC marker, quote (`\templatequote`), image with the values beside it (without an image: `templatevalues` with `\valuelabel` over the full column), base values, rules. The commands are in `utils/environments.tex`. Everything up to the base values stays in one column.
- Image credits are not printed at the image. The `image_credits` filter in `build` collects them, `templates.tex` puts them into `\imagecredits`, and the license chapter prints that list. Credits in `OWN_IMAGE_CREDITS` are left out, and without any other credit the list and its heading do not appear.
- Each template starts with `\worldchapter{\trans{{obj}_title}}{appendix-{key}}` and `\label{ch:appendix-{key}}`. Exception: `vehicle_machinery` has no chapter page and continues the vehicles chapter as its last section. Two i18n keys do not follow the object name: `riotgear_title` and `spell_modifications_title` (for `spell_templates`).

### LaTeX packages

Use the packages that are already loaded wherever you can, rather than adding new ones. The rulebook loads its packages in `document-body.tex` and the character sheet in `sheets/charactersheet.tex`. Both also get packages through `utils/*.tex`: luacode, etoolbox, babel, fontspec and xcolor. The rulebook uses tikz, tcolorbox, multicol, booktabs, enumitem, fontawesome5, hyperref, cleveref and scrlayer-scrpage. Add a new package only if none of these can do the job.

## Adding a new world-dependent element

Several places have to change together:
- chapter file pair
- `\includecontent` (inside `\wbif` if needed) in `document-body.tex`
- `images/chapters/{world}-{key}.jpg` for every world that includes the chapter
- `i18n_data` keys for any new `\trans` labels
- for a new appendix type: the template, `APPENDIX_OBJECTS`, and possibly `APPENDIX_WORLDS`
- for a new rules module: the matching panel on the character sheet, with stable field names
- `chapters/chapters.md`, the plain list of chapter names
