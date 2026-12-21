# Sources, Data and Code

## Sources

Records of the time, read on their pages:

{{guide.sources_record}}

Modern sources, paraphrased:

{{guide.sources_modern}}

Cited as further reading only:

{{guide.sources_cited}}

The works named under "Where to read each school" are listed there.
Every source, with its web address and the pages read, is in the file
`research/SOURCES.csv` in the guide's repository, and the page checks
for each drop-in are in the files `research/PAGE_CHECKS_*.md`.

## Contents of the guide

One module for each part of the book.

| Module | With the book's | Title |
| --- | --- | --- |
{{guide.plan_rows}}

## Data and code

Each module's numbers are computed by a short program in the
repository's `code/python` folder, with an R version of the same program
in `code/r`; the module's part "Work the numbers" names its files. The
small data files in `data/` give each figure with its unit, its source
and the book's ledger row, where there is one. Text is licensed CC BY
4.0, code MIT, and data CC BY 4.0; records of the time are in the public
domain.

## Reproducing This Guide

Each published version comes with the exact data, programs and records
of its checks: in the release file on Zenodo, and in the public
repository at the tag of the same version. To rebuild it from a clean
copy:

1. **Python** (3.10 or later; nothing else for the numbers):
   `python3 code/python/guide_numbers.py` computes every number and
   writes `build/numbers.json`; `python3 scripts/render.py` fills them
   into the text; `python3 scripts/check_guide.py` checks the sources,
   the quotations and the shape of each module.
2. **R** (4.1 or later): `python3 scripts/r_check.py` runs the R
   programs and compares their numbers with Python's, one by one. The
   file `research/R_CHECK.json` records the last such run: the R
   version, the date, and fingerprints of the numbers and of the R code.
3. **Tests:** `python3 -m pytest -q`, after `pip install pytest`, runs
   checks that the figures add up as the text says.
4. **The PDF and the web page:** pandoc, and XeLaTeX with the TeX Gyre
   Pagella fonts, build both; `make all` runs every step in order.

The numbers in a rebuilt guide should match the published one exactly.
If they do not, please report it as an error in the repository.

## An Accessible Edition

The guide is published in two forms: this PDF, and a web page (HTML)
with the same text. The web page is the accessible edition: its
headings, tables and lists are marked up as such, its mathematics is
written in MathML, which screen readers can speak, and it reflows to
any screen size. The guide has no pictures; every table is text. For
the most accessible reading, use the web (HTML) edition, linked from
<https://nekpress.ca/fed-guide>.
