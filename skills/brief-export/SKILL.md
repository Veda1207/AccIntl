---
name: brief-export
description: How to build the Excel or Word export of an existing account-intel brief. Used by the account-export command after the user has chosen a format.
user-invocable: false
---

# Brief export

Only build after the user has chosen Excel, Word or the one-file pack. Build that one only.

1. Check that Python 3 and the libraries are there. If the check fails, build nothing and install nothing: tell the user the exports need the Python packages `openpyxl` and `python-docx`, that the README says how to add them, and that `brief.md` is ready to use meanwhile.

   ```bash
   python3 -c "import openpyxl, docx"
   ```

2. Build the chosen format:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/build_xlsx.py" "${CLAUDE_PROJECT_DIR}/briefs/<slug>"
   ```

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/build_docx.py" "${CLAUDE_PROJECT_DIR}/briefs/<slug>"
   ```

   For everything in one Word file:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/build_docx.py" "${CLAUDE_PROJECT_DIR}/briefs/<slug>" --pack
   ```

3. The script reopens the file and prints `VERIFIED <path>`. No such line means the export failed: show the error and do not say a file exists.
4. Report the path.

Excel: one sheet per table, live source links, frozen headers, confidence as text so it filters. Word: a short narrative brief with heading styles and sources as endnotes. Pack: messages, questions, the whole brief and the probing guide, for your own use, not for the customer. None of them adds a fact that is not in `brief.md`.
