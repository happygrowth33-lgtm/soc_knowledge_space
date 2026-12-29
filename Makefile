PYTHON ?= python3

.PHONY: all build check
all: build
	$(MAKE) check

build:
	$(PYTHON) tools/wiki.py build
	$(PYTHON) tools/status.py build
	$(PYTHON) tools/dashboard.py

check:
	$(PYTHON) tools/wiki.py check
	$(PYTHON) tools/status.py check
	$(PYTHON) tools/dashboard.py --check
	$(PYTHON) -Werror -m unittest discover -s tests

# Both repositories are read at committed refs. The standalone build stays offline.
DESIGN ?= ../Anthropic_concept_to_gds

SYNC81 = $(PYTHON) tools/sync81.py "$(DESIGN)" --knowledge . --v8 data/v8.json --output sync/state.json

.PHONY: v8 v8-check sync-check
v8:
	$(PYTHON) tools/v8.py "$(DESIGN)"
	$(SYNC81)
	$(MAKE) all
	$(PYTHON) tools/v8.py "$(DESIGN)" --check
	$(SYNC81) --check

v8-check:
	$(PYTHON) tools/v8.py "$(DESIGN)" --check
	$(SYNC81) --check
	$(MAKE) check

sync-check: v8-check
	$(SYNC81) --check --strict
