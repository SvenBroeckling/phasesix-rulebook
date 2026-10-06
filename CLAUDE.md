# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

LaTeX sources for the rulebooks of the RPG system [phasesix.org](https://phasesix.org). A single source tree produces a separate PDF for each combination of **world book** (`phasesix`, `nexus`, `tirakan`), **language** (`de`, `en`) and **media** (`online`, `print`). Each combination also gets its own character sheet. Every world book has its own title, fonts, colours, background and chapter images, and set of chapters and appendices.

## Commands

The build is driven by the Python script `./build`, run with `uv`. There are no tests and no linter. `black` is a dependency and is the formatter for `build`.

```shell
uv sync                                          # install deps
uv run ./build                                   # build everything (3 worlds × 2 langs × 2 media, rulebooks + character sheets)
uv run ./build -i phasesix -l de -m online       # quickest full build (rulebook + character sheet) — use this to verify changes
uv run ./build -i "phasesix tirakan" -l de       # multiple values are space-separated in ONE quoted arg
uv run ./build -c -i tirakan -l de -m online     # character sheet only
uv run ./build -p ...                            # open results in firefox afterwards
uv run ./build -u                                # fetch appendix JSON from phasesix.org API → appendix/json/
uv run ./build -a                                # re-render appendix/latex/*.tex from JSON via Jinja2
uv run ./build -u -a -d                          # -d: use http://localhost:8000 instead of phasesix.org
uv run ./build --publish -i phasesix -l de       # upload the existing online rulebook and character sheet from output/, no LaTeX run (-m is ignored)
```

- `-u`, `-a` and `--publish` do nothing unless `API_KEY` is set in `.env` (see `.env.example`). `-a` also needs `appendix/json/`, which is gitignored and only created by `-u`.
- Outputs are `output/{id}_{lang}_{media}.pdf` and `output/charactersheet_{id}_{lang}_{media}.pdf`.
- LaTeX runs with `nonstopmode` and `check=False`, so **a failed build does not report an error**. If a PDF is missing or stale, check `logs/{jobname}.lualatex-N.log` (and `logs/{jobname}.texindy.log` for the index).
- All variants are compiled in parallel (one `lualatex` process per variant). Use `-i/-l/-m` to limit this while iterating.
- To run LaTeX by hand, pass the variant after the file name, in the same form the build script uses:
  `lualatex --output-directory=logs --jobname=nexus_en_online main-online.tex --identifier=nexus --lang=en`
- Rulebook pipeline: `lualatex` pass 1 → `texindy` (`german-duden`/`english`) → passes 2 and 3 (the final pass puts the index into the front TOC). The character sheet takes 2 passes.
- The `Dockerfile` (texlive base image) runs `build` as its entrypoint. Example usage is in the comments at the bottom of that file.

## Architecture

### Variant selection through Lua (`utils/i18n.tex`, `utils/worldbook.tex`)

LuaLaTeX reads `--lang=` and `--identifier=` from the process `arg` table inside `luacode*` blocks. They set the Lua globals `LANG` and `world_book.identifier` (defaults: `en`, `phasesix`). Every variant difference comes from these TeX macros:

- `\lang` expands to `de` or `en`. It is used to pick files: `chapters/combat_\lang`.
- `\wbidentifier` expands to the world id. It is used for files and images: `images/\wbidentifier-title.png`, `appendix/latex/weapons_\wbidentifier_\lang`.
- `\wbif{world}{then}{else}` is a world-book conditional. It is used in chapter prose, `document-body.tex` (which chapters and appendices are included), `utils/colors.tex`, `utils/fonts.tex` and the character sheet. Note that `\wbif{nexus}{}{X}` means "X in every world except nexus".
- `\trans{key}` looks up the key in the Lua table `i18n_data` (in `utils/i18n.tex`). It checks the active world's dataset (`book_title`, `book_subtitle`, `book_website`) first and then falls back to `i18n_data.all`. A missing key renders as `UNDEFINED_I18N_KEY:'key'` in the PDF. New appendix labels go into `all` with both `en` and `de`.
- babel, cleveref and csquotes are set up from `LANG` through `get_babel_lang_name()`.

`utils/i18n.tex` has to be loaded before `utils/worldbook.tex`, because worldbook reads `i18n_data`. The same load order is used in `document-body.tex` and `sheets/charactersheet.tex`.

### Document assembly

- `main-online.tex` sets `open=any, oneside` and `main-print.tex` sets `open=right` (two-sided). Both set `MEDIA` in Lua and `\input{document-body.tex}`, which holds the preamble, title page and the ordered list of `\includecontent{...}` chapters and appendices.
- `\mediaonline` is not used anywhere yet, and it is broken in `main-print.tex`: it is defined after `document-body.tex` is included and refers to `#2` with only one argument. Fix it before relying on it.
- Chapters live in `chapters/{name}_{de,en}.tex`. They always come in pairs, and a content change should normally be made in both languages. Each chapter starts with `\worldchapter[short]{Title}{imagekey}` (`utils/chapterpage.tex`), which renders a full-page image from `images/chapters/{world}-{imagekey}.png`. That image must exist for every world that includes the chapter. Chapter bodies are usually wrapped in `multicols`, and index terms are added with `\index{}`.
- Custom environments are defined in `utils/environments.tex`: `pexample` (examples, in the world's `examplecolor`) and `pquote`.
- The rulebook embeds the finished sheet PDF (`output/charactersheet_{id}_{lang}_{media}.pdf`) as full pages at the end of the Character chapter, through `\charactersheetpages` (`utils/charactersheetpages.tex`). `./build` builds the sheets first. If you run `lualatex` by hand, build the sheet first, or the book will show a "not found" note instead.
- `sheets/charactersheet.tex` is a standalone `scrartcl` that reuses the same utils. It switches language inline with `\tr{en}{de}`, not with `\trans`.
- The sheet's write-in elements carry invisible hyperref form fields, named in angle brackets (`\LabelLine<name>{...}`, `\SheetTable<weapons>{...}`; see `sheets/sheet-components.tex`). phasesix.org fills these fields by name with a character's values (`apps/characters/sheet_pdf.py` in the phasesix repo), so keep the names stable and use hyphens, not underscores (hyperref drops `_`). The fields have no border or background, so the printed sheet looks the same.

### Appendix pipeline

Data on phasesix.org → `./build -u` → `appendix/json/{obj}_{world}_{lang}.json` → `./build -a` renders `appendix/templates/{obj}.tex` → `appendix/latex/{obj}_{world}_{lang}.tex` (committed).

- **`appendix/latex/*.tex` is generated. Edit `appendix/templates/` instead.** You need the JSON and an API key to regenerate the output.
- The Jinja2 templates use custom delimiters so they do not clash with LaTeX braces: `<% %>` for blocks, `<< >>` for variables and `<# #>` for comments. The context variable is `categories`, a list of categories, each with its `objects`.
- Free text from the API goes through the `markdown_to_latex` filter in `build`. It converts headings, bold/italic/strike/code to LaTeX and escapes LaTeX special characters.
- The list of object types is `APPENDIX_OBJECTS` in `build`. `APPENDIX_WORLDS` limits some objects to certain worlds (e.g. `recipes` only for tirakan and phasesix). Which appendices appear in each book is decided separately by the `\wbif` blocks in `document-body.tex`.

### LaTeX packages

Use the packages that are already loaded wherever you can, rather than adding new ones. The rulebook loads its packages in `document-body.tex` and the character sheet in `sheets/charactersheet.tex`. Both also get packages through `utils/*.tex`: luacode, etoolbox, babel, fontspec and xcolor. The rulebook uses tikz, tcolorbox, multicol, booktabs, enumitem, fontawesome5, hyperref, cleveref and scrlayer-scrpage. Add a new package only if none of these can do the job.

### Adding a new world-dependent element

Several places have to change together:
- chapter file pair
- `\includecontent` (inside `\wbif` if needed) in `document-body.tex`
- `images/chapters/{world}-{key}.png` for every world that includes the chapter
- `i18n_data` keys for any new `\trans` labels
- for a new appendix type: the template, `APPENDIX_OBJECTS`, and possibly `APPENDIX_WORLDS`
