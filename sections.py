"""List the sections of a finished rulebook for the search on phasesix.org.

The titles come from the .toc file of the last LaTeX pass, the positions from the
named destinations in the PDF, and the texts from the PDF itself. There the
passages for the world book, the references and the labels are already resolved.
Needs pdfinfo and pdftotext (poppler-utils) on the host.
"""

import glob
import hashlib
import html
import json
import re
import subprocess
from bisect import bisect_left, bisect_right

LEVELS = {"chapter": 1, "section": 2, "subsection": 3, "subsubsection": 4}

# In points. The text has two columns, the page number stands below the text.
COLUMN_SPLIT = 300
FOOTER_HEIGHT = 55
# Lines whose middles are closer than this belong to the same row.
ROW_HEIGHT = 4
# A wider gap between two words separates the cells of a table.
CELL_GAP = 9
# Space between the top of a heading and the text below it.
HEADING_HEIGHT = 60

CONTENTS_LINE = re.compile(
    r"\\contentsline \{(\w+)\}\{(.*)\}\{(\w*)\}\{([^{}]*)\}%?$", re.M
)
DESTINATION = re.compile(r'^\s*(\d+) \[ XYZ\s+(\d+)\s+(\d+)\s.*\] "(.*)"$', re.M)
SHEET_LABEL = re.compile(r"\\newlabel\{charactersheet\}\{\{[^{}]*\}\{(\w+)\}")
TEXT_LINE = re.compile(r"<line (.*?)</line>", re.S)
TEXT_WORD = re.compile(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]+)<'
)
# Hearts of the wound track, and icons from the private use area.
ICONS = re.compile("[♥\ue000-\uf8ff\U000f0000-\U0010ffff]")
WORD = re.compile(r"\w[\w-]*")
# "Vor- und Nachteile" keeps its hyphen and the space.
CONJUNCTIONS = {"und", "oder", "bzw.", "and", "or", "to", "bis"}


def write_sections(jobname, world_identifier, language):
    """Write output/{jobname}.sections.json, which is uploaded with the PDF.

    The platform rejects the file when the PDF in the same request is another one.
    """
    pdf = f"output/{jobname}.pdf"
    with open(pdf, "rb") as f:
        pdf_sha256 = hashlib.file_digest(f, "sha256").hexdigest()
    sections = list_sections(jobname, language)
    data = {
        "format": 1,
        "world_identifier": world_identifier,
        "language": language,
        "pdf_sha256": pdf_sha256,
        "page_count": page_count(pdf),
        "sections": sections,
    }
    with open(sections_path(jobname), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return len(sections)


def sections_path(jobname):
    return f"output/{jobname}.sections.json"


def list_sections(jobname, language):
    """The sections of the chapters of output/{jobname}.pdf in the order of the book.

    The appendices are left out, because the platform searches its own data, and so
    are the licence and the index. The text of a section goes up to the next heading
    of any level.
    """
    pdf = f"output/{jobname}.pdf"
    with open(f"logs/{jobname}.toc") as f:
        contents = CONTENTS_LINE.findall(f.read())
    with open(f"logs/{jobname}.aux") as f:
        sheet = SHEET_LABEL.search(f.read())

    height = float(re.search(r"Page size:\s+\S+ x (\S+)", run("pdfinfo", pdf))[1])
    destinations = {
        # The destination is at the top edge of the heading.
        name: (int(page), int(x), height - int(y))
        for page, x, y, name in DESTINATION.findall(run("pdfinfo", "-dests", pdf))
        if re.match(r"(chapter|appendix|(sub)*section)\b", name)
        or name.startswith("page.")
    }
    # The image page of a chapter holds only its number and title.
    skipped_pages = {
        page
        for name, (page, _, _) in destinations.items()
        if re.match(r"(chapter|appendix)\.", name)
    }
    if sheet:
        first = destinations[f"page.{sheet[1]}"][0]
        pages = page_count(f"output/charactersheet_{jobname}.pdf")
        skipped_pages.update(range(first, first + pages))
    headings = [
        destination
        for name, destination in destinations.items()
        if not name.startswith("page.")
    ]
    rows, bands = read_rows(pdf, skipped_pages, headings)

    positions = [position for position, _ in rows]
    sections = []
    starts = []
    path = []
    in_appendix = False
    for kind, title, page, name in contents:
        if kind not in LEVELS:
            continue
        pdf_page, x, y = destinations[name]
        title = plain_title(title)
        band = bisect_right(bands.get(pdf_page, []), y)
        start = bisect_left(positions, (pdf_page, band, x >= COLUMN_SPLIT, y - 3))
        if kind != "chapter":
            start = find_title(rows, start, title)
        starts.append(start)
        in_appendix = in_appendix or name.startswith("appendix.")
        if in_appendix:
            continue
        level = LEVELS[kind]
        path = [parent for parent in path if parent[0] < level] + [(level, title)]
        sections.append(
            {
                "level": level,
                "path": [title for _, title in path],
                "title": title,
                "pdf_page": pdf_page,
                "printed_page": page or None,
            }
        )
    starts.append(len(rows))

    # Headings that are not listed ("\paragraph") stay part of the text.
    words = source_words(language)
    for section, start, end in zip(sections, starts, starts[1:]):
        text = join_lines([text for _, text in rows[start:end]], words)
        if section["level"] > 1:
            text = remove_title(text, section["title"])
        section["text"] = text
    return sections


def find_title(rows, start, title):
    """The row of the heading. The end of the text above it can come first."""
    for index in range(start, min(start + 3, len(rows))):
        words = letters(rows[index][1].split())
        if words and letters(title.split()).startswith(words[:12]):
            return index
    return start


def page_count(pdf):
    return int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", pdf))[1])


def run(*command):
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout


def read_rows(pdf, skipped_pages, headings):
    """The rows of text as (position, text), in reading order.

    headings holds the destinations as (page, x, y from the top). A position is the
    page, the band on the page, the column and y. Text over the full width starts a
    new band, and both columns above it are read first.
    """
    rows = []
    bands = {}
    pages = run("pdftotext", "-bbox-layout", pdf, "-").split("<page ")[1:]
    for number, page in enumerate(pages, 1):
        if number in skipped_pages:
            continue
        height = float(re.search(r'height="([\d.]+)"', page)[1])
        cells = [
            cell
            for line in TEXT_LINE.findall(page)
            for cell in read_cells(line)
            if cell[1] < height - FOOTER_HEIGHT
        ]
        bands[number] = find_bands(
            cells, [y for page, x, y in headings if page == number and x < COLUMN_SPLIT]
        )
        lines = [
            (bisect_right(bands[number], y), x >= COLUMN_SPLIT, y, x, text)
            for x, y, _, text in cells
        ]
        rows += [
            ((number, *row[0][:3]), " ".join(cell[-1] for cell in row))
            for row in join_cells(group_rows(lines))
        ]
    return rows, bands


def read_cells(line):
    """The cells of a line as (left, middle, right, text), without the icons."""
    cells = []
    for left, top, right, bottom, text in TEXT_WORD.findall(line):
        left, right = float(left), float(right)
        text = ICONS.sub("", html.unescape(text)).strip()
        if not text:
            continue
        if cells and left - cells[-1][2] < CELL_GAP:
            cells[-1][2] = right
            cells[-1][3] += f" {text}"
        else:
            cells.append([left, (float(top) + float(bottom)) / 2, right, text])
    return cells


def find_bands(cells, headings):
    bands = []
    wide = False
    for left, y, right, _ in sorted(cells, key=lambda cell: cell[1]):
        was_wide, wide = wide, left < COLUMN_SPLIT - 20 and right > COLUMN_SPLIT + 20
        if wide and not was_wide:
            above = [top for top in headings if y - HEADING_HEIGHT < top < y]
            bands.append(min(above, default=y - 1))
    return bands


def group_rows(lines):
    """Put lines of the same height together, such as the cells of a table."""
    rows = []
    for line in sorted(lines):
        first = rows[-1][0] if rows else None
        if first and line[:2] == first[:2] and line[2] - first[2] < ROW_HEIGHT:
            rows[-1].append(line)
        else:
            rows.append([line])
    return [sorted(row, key=lambda line: line[3]) for row in rows]


def join_cells(rows):
    """Complete a word that is broken inside a table cell, from the row below."""
    for row, below in zip(rows, rows[1:]):
        for index, (band, column, y, x, text) in enumerate(row[:-1]):
            if not re.search(r"\w-$", text):
                continue
            for cell in below:
                if cell[:2] == (band, column) and abs(cell[3] - x) < 3:
                    row[index] = (band, column, y, x, text[:-1] + cell[4])
                    below.remove(cell)
                    break
    return [row for row in rows if row]


def source_words(language):
    """All words of the sources, to tell a hyphen of the text from a word break."""
    paths = glob.glob(f"chapters/*_{language}.tex")
    paths += glob.glob(f"appendix/latex/*_{language}.tex") + ["utils/i18n.tex"]
    words = set()
    for path in paths:
        with open(path) as f:
            words.update(WORD.findall(f.read().replace("\\-", "").lower()))
    return words


def join_lines(lines, words):
    text = ""
    for line in lines:
        if not text:
            text = line
        elif re.search(r"\w-$", text):
            text = join_word(text, line, words)
        else:
            text += f" {line}"
    return text


def join_word(text, line, words):
    if line.split()[0] in CONJUNCTIONS:
        return f"{text} {line}"
    start = WORD.findall(text.lower())[-1]
    end = WORD.match(line)
    end = end[0] if end else ""
    joined, hyphenated = start[:-1] + end.lower(), start + end.lower()
    if joined not in words and (hyphenated in words or not end[:1].islower()):
        return text + line
    return text[:-1] + line


def plain_title(title):
    title = re.sub(r"\\numberline ?\{\w*\}|\\nonumberline ?", "", title)
    title = re.sub(r"\\([&%#_$])", r"\1", title).replace("~", " ")
    title = title.replace("``", "“").replace("''", "”").replace("--", "–")
    return " ".join(title.split())


def remove_title(text, title):
    """Cut the heading off the start of the text."""
    count = len(title.split())
    if letters(text.split()[:count]) == letters(title.split()):
        return " ".join(text.split()[count:])
    return text


def letters(words):
    return "".join(re.sub(r"\W", "", word).casefold() for word in words)
