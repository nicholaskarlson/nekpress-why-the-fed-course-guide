# NEKpress course guide: Why the Fed Was Built.
# make all      numbers, checks (R too, if installed), PDF and HTML
# make r-check  run the R programs and update research/R_CHECK.json
# make release-check   what is left before v1.0 (fails while a draft)
# make release-zip     the release file for Zenodo, from the tag of guide.json's version
#
# R runs on this machine only. CI never installs R; it checks that
# research/R_CHECK.json matches the numbers and R code being pushed.

PY ?= python3
PANDOC ?= pandoc
OUT := build/why-the-fed-course-guide

# Newer pandoc deprecates --mathml in favour of --math-method=mathml.
MATHML := $(shell $(PANDOC) --help 2>/dev/null | grep -q -- '--math-method' && echo --math-method=mathml || echo --mathml)

PANDOC_COMMON := build/guide.md --from=markdown --toc --toc-depth=1 \
	--lua-filter=latex/further.lua

.PHONY: all numbers render check pdf html release-check release-zip r-check clean

all: check pdf html

numbers:
	$(PY) code/python/guide_numbers.py

render: numbers
	$(PY) scripts/render.py

check: render
	$(PY) scripts/check_guide.py
	$(PY) scripts/r_check.py
	ruff check .
	$(PY) -m pytest -q

pdf: render
	$(PANDOC) $(PANDOC_COMMON) --pdf-engine=xelatex \
	  -H latex/header.tex \
	  -V documentclass=article -V fontsize=11pt \
	  -V geometry:letterpaper -V geometry:margin=1in \
	  -V mainfont="TeX Gyre Pagella" \
	  -V colorlinks=true -V linkcolor=black -V urlcolor=nekink -V toccolor=black \
	  -o $(OUT).pdf
	@echo "$(OUT).pdf"

html: render
	$(PANDOC) $(PANDOC_COMMON) --standalone --embed-resources $(MATHML) \
	  --css=css/guide.css --metadata=pagetitle:"Why the Fed Was Built: Course Guide" \
	  -o $(OUT).html
	@echo "$(OUT).html"

r-check: numbers
	$(PY) scripts/r_check.py

release-check:
	$(PY) scripts/release_check.py

release-zip:
	$(PY) scripts/release_zip.py

clean:
	rm -rf build
