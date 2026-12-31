"""Builds the Excel export. Usage: build_xlsx.py briefs/<slug>"""
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

from brief_parser import LINK, TABLES, URL, load_for_export, output_path, plain

NARROW = {"#": 7, "Date": 13, "As of": 16, "Confidence": 13, "Date accessed": 15,
          "Observed or Hypothesis": 16, "Partner needed?": 22, "Field": 26, "Name": 24}
LINK_FONT = Font(color="0563C1", underline="single")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    brief = load_for_export(folder)
    book = Workbook()
    book.remove(book.active)

    for name, columns in TABLES:
        sheet = book.create_sheet(name.split(". ", 1)[1][:31])
        sheet.append(columns)
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for r, row in enumerate(brief["tables"][name], 2):
            for c, value in enumerate(row, 1):
                cell = sheet.cell(r, c, plain(value))
                cell.data_type = "s"  # a value starting with "=" stays text
                linked = LINK.findall(value)
                single = columns[c - 1] in ("Source", "URL") and len({u for _, u in linked}) == 1
                url = linked[0][1] if single else None
                if columns[c - 1] == "URL" and not url:
                    bare = URL.search(value)
                    url = bare[0] if bare else None
                if url:
                    cell.hyperlink = url
                    cell.font = LINK_FONT
        for c, column in enumerate(columns, 1):
            sheet.column_dimensions[get_column_letter(c)].width = NARROW.get(column, 40)
        for line in sheet.iter_rows():
            for cell in line:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToHeight = 0
        sheet.sheet_properties.pageSetUpPr.fitToPage = True

    path = output_path(folder, brief["company"], ".xlsx")
    book.save(path)

    check = load_workbook(path)
    for sheet, (name, _) in zip(check.worksheets, TABLES):
        if sheet.max_row != len(brief["tables"][name]) + 1:
            sys.exit(f"ERROR {sheet.title}: row count is wrong after reopening")
    print(f"VERIFIED {path} ({len(check.sheetnames)} sheets)")


if __name__ == "__main__":
    main()
