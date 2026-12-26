# SPDX-License-Identifier: MIT
PYTHON ?= python3
# Pin pdfTeX timestamps to the revision date (26 December 2026, 00:00 IST).
export SOURCE_DATE_EPOCH = 1798223400
export FORCE_SOURCE_DATE = 1
export TZ = UTC
EDITIONS = paper.pdf paper.md paper.html attack.svg
TEXFLAGS = -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build
KATEX = build/reader/node_modules/katex/package.json

.PHONY: check check-long check-editions paper pdf editions

build:
	mkdir -p build

check: | build
	$(PYTHON) checks/verify_welfare.py > build/verification.txt
	diff -u checks/expected/verification.txt build/verification.txt
	$(PYTHON) checks/check_hidden_looks.py > build/hidden_looks.txt
	diff -u checks/expected/hidden_looks.txt build/hidden_looks.txt
	$(PYTHON) checks/check_two_voters.py > build/two_voters.txt
	diff -u checks/expected/two_voters.txt build/two_voters.txt
	$(PYTHON) checks/check_growing_looks.py > build/growing_looks.txt
	diff -u checks/expected/growing_looks.txt build/growing_looks.txt

check-long: | build
	$(PYTHON) checks/check_long_delay.py > build/long_delay.txt
	diff -u checks/expected/long_delay.txt build/long_delay.txt

pdf: | build
	pdflatex $(TEXFLAGS) paper.tex > build/pass1.txt
	pdflatex $(TEXFLAGS) paper.tex > build/pass2.txt
	pdflatex $(TEXFLAGS) paper.tex > build/pass3.txt
	! grep -E 'undefined references|undefined citations|Rerun to get|Overfull' build/pass3.txt

$(KATEX): | build
	npm install --prefix build/reader --ignore-scripts --no-audit --no-fund katex@0.16.22

editions: pdf $(KATEX)
	$(PYTHON) tools/render.py

paper: editions
	cp $(addprefix build/,$(EDITIONS)) .

check-editions: editions
	@for name in $(EDITIONS); do \
		cmp "$$name" "build/$$name" || { echo "Stale $$name. Run make paper with the release toolchain."; exit 1; }; \
	done
	@echo "All four editions match the fresh build."
