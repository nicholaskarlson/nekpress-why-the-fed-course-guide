# Why the Fed Was Built: Course Guide

*Theory, Data and Debates* — the free companion to *Why the Fed Was Built:
A Banking Panic, a Secret Meeting, and the Fight for America's Central
Bank, 1907–1914* (NEKpress Economics Series).

One module for each part of the book. Each module has the same seven
parts: learning goals; the model (with algebra in *Going further* boxes);
an exercise on the records; "Work the numbers" (the module's data and its
Python and R programs, one idea about working with data, a check and a
change to try); a dated "then and now"; how each school of thought reads
the evidence; and answers, open assignments and further reading.

**Status:** version 1.0, published on Zenodo on 22 December 2026, DOI
[10.5281/zenodo.25515496](https://doi.org/10.5281/zenodo.25515496). To
cite every version, use the concept DOI
[10.5281/zenodo.25515495](https://doi.org/10.5281/zenodo.25515495), which
always leads to the newest; the book cites that one.
All fourteen modules (0–13) and the front and back pages are checked
(`guide.json` says what "checked" means). The Zenodo record holds the
PDF, the web (HTML) edition, and the data and code: a file built from the
tag `v1.0` by `scripts/release_zip.py` with what "Reproducing This Guide"
promises (data, programs, text and layout sources, and the records of
the checks). This repository holds the same files, with the history of
every change to them.

**Review records:** the guide's text names two files that are not in
this repository: `docs/BLIND_READ.md`, the prompt for the blind reads,
and `research/BLIND_READ_FIXES.md`, each finding and its answer. On 22
December 2026 they were moved, with the three blind-read replies and the
author's working notes, to a private archive, and this repository's
history was rewritten without them; the files of version 1.0 are
unchanged (the release file on Zenodo, rebuilt from the tag `v1.0`, is
identical byte for byte). What the blind reads found is stated in the
guide itself, under "This version". The next version will no longer
name those files.

**Taking part:** errors in the guide go to this repository's Issues.
Discussion of the schools of thought, and of how widely each is taught
and held, is in a second repository,
[econ-ideas](https://github.com/nicholaskarlson/econ-ideas), which holds
the plan, the codebook, the data and the programs for that work.

## Build

Needs Python 3.10+, pandoc, and XeLaTeX with TeX Gyre Pagella for the PDF.
R runs on your own machine, never on GitHub: `make check` runs the R
programs when R is installed and records the match in
`research/R_CHECK.json`. CI does not install R; it checks that the record
matches the numbers and the R code being pushed, so a change to either
needs one local `make check` before it is pushed.

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install pytest ruff
make all          # numbers, checks, PDF and HTML in build/
make r-check      # R alone (make check already runs it)
make release-check   # lists what is left before v1.0
```

## How the numbers work

The text never types a computed number. It writes `{{m1.wstar_30}}`, and
`scripts/render.py` fills in the value that `code/python/guide_numbers.py`
computed. A missing value stops the build.

## Layout

| Path | What |
| --- | --- |
| `guide/` | The text, one Markdown file per part |
| `guide.json` | Title, version, the plan of modules, status and release checks |
| `code/python`, `code/r` | The programs behind every number |
| `data/` | Small CSV files, each row with its source |
| `research/` | Source register and page checks (every quotation read on the page it comes from) |
| `scripts/` | Render, checks, release gate |
| `latex/`, `css/` | PDF and HTML styling |
| `tests/` | Anchors, data–code agreement, R parity, rendering and checks |

## Rules

The series' rules apply: claims of fact cited to their sources; every quotation read on the
page it comes from (for a printed record, an image of its page; for a
web page, the page itself); records, US government works and works of
1930 or earlier quoted, other later works paraphrased apart from titles
and a short official phrase; ideas named, not today's political camps. The guide aims
to give each school its strongest case and a prediction the records
could test. That aim is hard to meet and never finished: readers are
invited to say, on GitHub, where a school is not given its due, and the
guide changes in versions.

## Licence

Text CC BY 4.0; code MIT; data CC BY 4.0; records of the time public
domain. See `LICENSE`.
