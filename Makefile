# NEKpress course guide: Why the Fed Was Built.
# make all      numbers, checks, PDF and HTML
# make release-check   what is left before v1.0 (fails while a draft)

PY ?= python3
PANDOC ?= pandoc
OUT := build/why-the-fed-course-guide

PANDOC_COMMON := build/guide.md --from=markdown --toc --toc-depth=1 \
	--lua-filter=latex/further.lua

.PHONY: all numbers render check pdf html release-check r-check clean

all: check pdf html

numbers:
	$(PY) code/python/guide_numbers.py

render: numbers
	$(PY) scripts/render.py

check: render
	$(PY) scripts/check_guide.py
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
	$(PANDOC) $(PANDOC_COMMON) --standalone --embed-resources --mathml \
	  --css=css/guide.css --metadata=pagetitle:"Why the Fed Was Built: Course Guide" \
	  -o $(OUT).html
	@echo "$(OUT).html"

r-check: numbers
	Rscript code/r/run_model.R > build/r_numbers.txt
	Rscript code/r/bank_stress.R >> build/r_numbers.txt
	$(PY) -m pytest -q tests/test_r_parity.py

release-check:
	$(PY) scripts/release_check.py

clean:
	rm -rf build
