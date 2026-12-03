# Nexora Final Project Report

This directory contains the final TIET report source and its generated evidence assets. The application repository was audited read-only; all deliverables in this directory are documentation artifacts.

## Build

The editable report is authored in LaTeX using the supplied TIET `tietreport.cls` class. The normal build is:

```powershell
tectonic --keep-logs --keep-intermediates --outdir output main.tex
```

Run the command from this directory. Tectonic could not be used in the current environment because its TeX bundle was not cached and the network fetch was blocked. A PDF was therefore produced with the local ReportLab renderer (`build_pdf.py`) from the same chapter text and evidence, not by compiling LaTeX. The LaTeX source remains the editable master; compile it in an environment with a TeX bundle for the class-controlled layout. The bibliography is included with `thebibliography`, so a separate BibTeX/Biber pass is not needed.

Fallback PDF build, using the bundled Codex Python runtime with ReportLab:

```powershell
& 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1201-1055-0_26.1201.1055.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe' build_pdf.py
```

Editable diagram source is in `diagrams/` (TikZ `.tex` snippets). Browser screenshots are in `figures/screenshots/`. The ZIP archive contains the source, class, references, diagrams, and images.

## Evidence notes

- Claims describe the checked-in source and configuration as audited on 2 December 2026 (Asia/Calcutta).
- The live deployment was viewed read-only. Screenshots show public landing and login pages; authenticated views were not accessed.
- Automated test files and a small offline recommendation evaluation artifact exist. Tests were not run while preparing this report, and deployed database state was not queried.
- The supplied PDF is a fallback-rendered PDF, not a LaTeX-compiled artifact. The source package contains both the LaTeX master and the reproducible fallback renderer.
- Structural verification found 38 pages and searchable report text. No local PDF rasterizer was available for PNG-based visual inspection; review the output in a PDF viewer before formal submission.
- The README says 74 tests passed and the earlier report prototype says 77; a source scan finds 79 test functions in `backend/tests/`. The current passing count is therefore marked unverified.
- The README and report prototype disagree on the supervisor's name. The report uses `[TO BE CONFIRMED]`.
- The reference `ParkEase_Final_Report.pdf` was not present in the workspace or supplied attachment directory. The existing TIET class and prototype informed layout; no ParkEase content is used.

## Personal and course details requiring confirmation

The team names, roll numbers, group, program, and course are transcribed from repository documentation. Confirm the supervisor's exact name/title, report submission date, and whether the declaration page needs signatures before submission.
