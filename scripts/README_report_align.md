# Report DOCX alignment script

This script aligns the Master's project report DOCX with the official template: margins, fonts, tables, figure placeholders, and removal of template artifacts.

## Requirements

- **Python 3.7+** with `pip`
- Install: `pip install python-docx`

## Usage

From the `scripts` folder (or with paths as arguments):

```bash
# Use default paths (report and output in Downloads)
python docx_report_align.py

# Or specify paths
python docx_report_align.py "C:\Users\willi\Downloads\Scaler Neovarsity _ Academy Project Report Template (Backend Specialization).docx" "C:\Users\willi\Downloads\project_report_structured_v1.docx"
```

**Input:** Your current report DOCX (not overwritten)  
**Output:** `project_report_structured_v1.docx` (new file) and `CHANGELOG_report_structure.md` in the same folder as the output DOCX.

## What the script does

1. Sets page margins (1.25 in L/R, 1 in T/B) and applies Times New Roman (14 pt bold headings, 12 pt body)
2. Removes tokens `PROJECT_ANALYSIS`, `ORDER_PLACEMENT_REQUEST_FLOW` and template instructions; fixes "Match 2026" → "March 2026"
3. Updates List of Tables and List of Figures with the required entries
4. Inserts tables (1.1–1.2, 2.1, 3.1, 4.1, 5.1–5.4, 6.1–6.2, 7.1) after their section headings when missing
5. Inserts figure placeholders `[INSERT FIGURE X.X HERE]` with captions in the appropriate sections
6. Appends the "Potential Additional Figures for Expansion" appendix
7. Writes the changelog file

Run the script on a machine where Python and python-docx are installed to generate the output DOCX.
