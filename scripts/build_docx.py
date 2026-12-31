"""Builds the Word export. Usage: build_docx.py briefs/<slug> [--pack]

--pack puts everything in one file: messages, questions, the brief and the probing guide.

python-docx has no endnote support, so this adds a real endnotes part by hand.
"""
import re
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from docx.oxml import OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt

from brief_parser import (LINK, URL, is_separator, load_for_export, output_path, plain,
                          split_row)

CITATION = re.compile(LINK.pattern + r"|\b(S\d+)\b")
ENDNOTES_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.endnotes+xml"


def element(tag, **attributes):
    node = OxmlElement(tag)
    for key, value in attributes.items():
        node.set(qn(f"w:{key}"), str(value))
    return node


class Writer:
    def __init__(self, brief):
        self.doc = Document()
        self.sources = {row[0]: row for row in brief["tables"]["8. Sources"]}
        self.notes = []  # source ids, in the order first cited

    def superscript(self, paragraph, child=None):
        run = paragraph.add_run()
        run.font.superscript = True
        if child is not None:
            run._r.append(child)
        return run

    def cite(self, paragraph, source):
        """First citation creates the endnote; later ones point back to it."""
        if source not in self.notes:
            self.notes.append(source)
            number = len(self.notes)
            run = self.superscript(paragraph, element("w:endnoteReference", id=number))
            run._r.addprevious(element("w:bookmarkStart", id=number, name=f"note_{source}"))
            run._r.addnext(element("w:bookmarkEnd", id=number))
            return
        # Each piece of the field needs its own run, or the number loses its superscript.
        code = element("w:instrText")
        code.text = f" NOTEREF note_{source} \\h "
        self.superscript(paragraph, element("w:fldChar", fldCharType="begin"))
        self.superscript(paragraph, code)
        self.superscript(paragraph, element("w:fldChar", fldCharType="separate"))
        self.superscript(paragraph).text = str(self.notes.index(source) + 1)
        self.superscript(paragraph, element("w:fldChar", fldCharType="end"))

    def write(self, paragraph, markdown):
        """Adds text, turning [S3](url) or a bare S3 into an endnote reference."""
        position = 0
        for match in CITATION.finditer(markdown):
            source = match[1] or match[3]
            if source not in self.sources:
                continue
            before = plain(markdown[position:match.start()])
            if before or not position:
                paragraph.add_run(before)
            else:
                self.superscript(paragraph).text = ", "
            self.cite(paragraph, source)
            position = match.end()
        paragraph.add_run(plain(markdown[position:]))
        return paragraph

    def save(self, path):
        def note(number, source):
            _, url, publisher, accessed, _, status = self.sources[source]
            link = URL.search(url)
            text = f" {plain(publisher)}. {link[0].rstrip(')') if link else plain(url)}. " \
                   f"Accessed {plain(accessed)}. {plain(status)}."
            return (f'<w:endnote w:id="{number}"><w:p><w:r><w:rPr><w:vertAlign w:val="superscript"/>'
                    f'</w:rPr><w:endnoteRef/></w:r><w:r><w:rPr><w:sz w:val="18"/></w:rPr>'
                    f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p></w:endnote>')

        xml = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:endnotes {nsdecls("w")}>'
               '<w:endnote w:type="separator" w:id="-1"><w:p><w:r><w:separator/></w:r></w:p></w:endnote>'
               '<w:endnote w:type="continuationSeparator" w:id="0"><w:p><w:r>'
               '<w:continuationSeparator/></w:r></w:p></w:endnote>'
               + "".join(note(n, s) for n, s in enumerate(self.notes, 1)) + "</w:endnotes>")
        part = Part(PackURI("/word/endnotes.xml"), ENDNOTES_TYPE, xml.encode(),
                    self.doc.part.package)
        self.doc.part.relate_to(part, RELATIONSHIP_TYPE.ENDNOTES)
        for section in self.doc.sections:  # 1, 2, 3 rather than i, ii, iii
            properties = element("w:endnotePr")
            properties.append(element("w:numFmt", val="decimal"))
            section._sectPr.insert_element_before(
                properties, "w:type", "w:pgSz", "w:pgMar", "w:cols")
        self.doc.save(path)


def add_messages(doc, folder):
    """Copies the ready-to-send messages from outreach.md."""
    path = Path(folder) / "outreach.md"
    if not path.is_file():
        doc.add_heading("Messages", 1)
        doc.add_paragraph("Not written yet. Run /account-intel:account-outreach first.")
        return
    parts = re.split(r"^## +(.+?)\s*$", path.read_text(encoding="utf-8"), flags=re.M)
    doc.add_heading("Messages", 1)
    for line in re.findall(r"^- ((?:To|Warning): .+)$", parts[0], re.M):
        doc.add_paragraph(line)
    for name, body in zip(parts[1::2], parts[2::2]):
        block = re.search(r"```text\n(.*?)\n```(.*)", body, re.S)
        if not block:
            continue
        doc.add_heading(name, 2)
        for paragraph in re.split(r"\n\s*\n", block[1]):
            added = doc.add_paragraph(paragraph)
            added.paragraph_format.left_indent = Cm(0.6)
            added.paragraph_format.right_indent = Cm(5)
        note = re.sub(r"<!--\s*|\s*-->", "", block[2]).strip()
        for line in filter(None, map(str.strip, note.splitlines())):
            doc.add_paragraph().add_run(line).italic = True


def add_guide(doc):
    """Appends reference/probing-guide.md."""
    text = (Path(__file__).parent.parent / "reference" / "probing-guide.md").read_text(encoding="utf-8")
    table = None
    for line in text.splitlines():
        heading = re.match(r"(#+) (.+)", line)
        if line.startswith("|"):
            cells = split_row(line)
            if is_separator(cells):
                continue
            if table is None:
                table = doc.add_table(rows=1, cols=len(cells), style="Light Grid Accent 1")
                table.rows[0]._tr.get_or_add_trPr().append(element("w:tblHeader", val="true"))
                row = table.rows[0]
            else:
                row = table.add_row()
            row._tr.get_or_add_trPr().append(element("w:cantSplit", val="true"))
            for cell, value in zip(row.cells, cells):
                cell.paragraphs[0].add_run(plain(value)).font.size = Pt(8.5)
            continue
        table = None
        if heading:
            level = len(heading[1])
            if level == 1:
                doc.add_page_break()
            doc.add_heading(heading[2], min(level, 3))
        elif re.match(r"\d+\. ", line):
            doc.add_paragraph(plain(line.split(". ", 1)[1]), style="List Number")
        elif line.strip():
            doc.add_paragraph(plain(line))


def build(brief, folder=None):
    """With a folder, builds the one-file pack."""
    out = Writer(brief)
    doc, tables, meta = out.doc, brief["tables"], brief["meta"]
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = Cm(29.7), Cm(21)
    section.left_margin = section.right_margin = Cm(1.8)
    section.top_margin = section.bottom_margin = Cm(1.8)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10.5)

    doc.add_heading(f"{brief['company']}: account {'pack' if folder else 'brief'}", 0)
    out.write(doc.add_paragraph(), f"{meta.get('Entity', '')}")
    doc.add_paragraph(f"Generated {meta.get('Generated')}. News refreshed "
                      f"{meta.get('News refreshed')}. Numbers in superscript refer to the "
                      "sources at the end.")
    if meta.get("Notes", "None").strip(". ").lower() != "none":
        doc.add_heading("Read this first", 1)
        out.write(doc.add_paragraph(), meta["Notes"])

    def fact(lead, *texts):
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.add_run(f"{plain(lead)}: ").bold = True
        for text in texts:
            out.write(paragraph, text)

    def citations(cell):
        return "".join(f"[{label}]({url})" for label, url in LINK.findall(cell))

    def grid(titles, widths, rows):
        table = doc.add_table(rows=1, cols=len(titles), style="Light Grid Accent 1")
        table.autofit = False
        for column, width in zip(table.columns, widths):
            column.width = Cm(width)
        table.rows[0]._tr.get_or_add_trPr().append(element("w:tblHeader", val="true"))
        for row, values in [(table.rows[0], titles)] + [(table.add_row(), r) for r in rows]:
            row._tr.get_or_add_trPr().append(element("w:cantSplit", val="true"))
            for cell, value, width in zip(row.cells, values, widths):
                cell.width = Cm(width)
                out.write(cell.paragraphs[0], value)
                for run in cell.paragraphs[0].runs:
                    run.font.size = Pt(8.5)

    def snapshot():
        doc.add_heading("Snapshot", 1)
        for field, value, source, _ in tables["1. Company snapshot"]:
            fact(field, value, "" if LINK.search(value) else citations(source))

    def news():
        doc.add_heading("What's new", 1)
        for day, event, signals, source, label in tables["2. What's new"]:
            fact(day, event, "" if LINK.search(event) else citations(source), f" ({label}). ", signals)

    def solutions():
        doc.add_heading("Solution map", 1)
        keep = [("#", 0, 0.8), ("Signal", 1, 4.6), ("Business problem", 2, 4.6),
                ("Stack options", 4, 4.4), ("What we deliver", 5, 3.8), ("Partner needed?", 6, 2.4),
                ("Why now", 8, 3.5), ("Confidence", 9, 2.0)]
        rows = [[re.sub(r"T[23]-r\d+:?\s*", "", r[column]) for _, column, _ in keep]
                for r in tables["5. Solution map"]]
        grid([k[0] for k in keep], [k[2] for k in keep], rows)
        if folder:
            doc.add_heading("Who owns it and what to check", 2)
            for r in tables["5. Solution map"]:
                fact(f"Row {r[0]}, {r[7]}", f"Needs: {r[3]}. Check on the call: {r[10]}")

    def stakeholders():
        doc.add_heading("Stakeholders", 1)
        for name, title, priority, channel, source in tables["6. Stakeholder map"]:
            fact(name, title, citations(source), f". Likely priority: {priority}. "
                 f"Best channel: {channel}")

    def questions():
        doc.add_heading("Discovery questions", 1)
        rows = []
        for number, question, answer in tables["7. Discovery questions"]:
            asked = re.fullmatch(r"(.+?)\s*Follow up: (.+)", question)
            read = re.fullmatch(r"Strong: (.+?)\s*Weak: (.+?)\s*Then pitch: (.+)", answer)
            if not (asked and read):
                fact(number, question, " ", answer)
                continue
            rows.append((number, *asked.groups(), *read.groups()))
        if rows:
            grid(("#", "Ask", "Follow up", "Strong answer", "Weak answer", "Then pitch"),
                 (1.0, 5.6, 4.6, 5.0, 4.8, 5.1), rows)

    def context():
        doc.add_heading("Industry context", 1)
        for point, why, evidence, applies in tables["3. Industry context"]:
            fact(point, why, ". Evidence: ", evidence, ". Applies here? ", applies)
        doc.add_heading("Procurement and peer signals", 1)
        for peer, signal, source, implication in tables["4. Procurement and peer signals"]:
            fact(peer, signal, citations(source), ". ", implication)
        doc.add_paragraph("GeM shows government tenders and which sellers are listed in a category. "
                          "It is not evidence about any private company's internal systems.")

    if folder:
        add_messages(doc, folder)
        order = (questions, solutions, stakeholders, news, snapshot, context)
    else:
        order = (snapshot, news, solutions, stakeholders, questions)
    for section_writer in order:
        section_writer()
    if folder:
        add_guide(doc)

    unused = [r for r in tables["8. Sources"] if r[0] not in out.notes]
    if unused:
        doc.add_heading("Other sources checked", 1)
        for _, url, publisher, _, used_for, status in unused:
            link = URL.search(url)
            fact(publisher, f"{link[0].rstrip(')') if link else plain(url)} ({status}). {used_for}")
    doc.add_heading("Sources", 1)
    return out


def main():
    pack = sys.argv[2:] == ["--pack"]
    if len(sys.argv) != 2 and not pack:
        sys.exit(__doc__)
    folder = sys.argv[1]
    brief = load_for_export(folder)
    path = output_path(folder, brief["company"], ".docx", "pack" if pack else "brief")
    out = build(brief, folder if pack else None)
    out.save(path)

    headings = [p.text for p in Document(path).paragraphs if p.style.name.startswith("Heading")]
    with zipfile.ZipFile(path) as package:
        endnotes = package.read("word/endnotes.xml").decode().count("<w:endnoteRef/>")
    if "Solution map" not in headings or endnotes != len(out.notes):
        sys.exit("ERROR the document did not reopen as expected")
    print(f"VERIFIED {path} ({len(headings)} sections, {endnotes} endnotes)")


if __name__ == "__main__":
    main()
