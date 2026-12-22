PYTHON ?= python3
# Pin pdfTeX timestamps so rebuilds with the same toolchain can be compared.
export SOURCE_DATE_EPOCH = 1797811200
export FORCE_SOURCE_DATE = 1
export TZ = UTC
EDITIONS = paper.pdf paper.md paper.html attack.svg
TEXFLAGS = -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build
KATEX = build/reader/node_modules/katex/package.json

.PHONY: check check-long check-editions paper pdf editions

build:
	mkdir -p build

check: | build
	$(PYTHON) verify_welfare.py > build/verification.txt
	diff -u verification.txt build/verification.txt
	$(PYTHON) check_hidden_looks.py > build/hidden_looks.txt
	diff -u hidden_looks.txt build/hidden_looks.txt
	$(PYTHON) check_two_voters.py > build/two_voters.txt
	diff -u two_voters.txt build/two_voters.txt
	$(PYTHON) check_growing_looks.py > build/growing_looks.txt
	diff -u growing_looks.txt build/growing_looks.txt

check-long: | build
	$(PYTHON) check_long_delay.py > build/long_delay.txt
	diff -u long_delay.txt build/long_delay.txt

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
