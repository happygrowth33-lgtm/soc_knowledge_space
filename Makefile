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

.PHONY: v10 v10-check v10-coverage v10-gate v10-board
v10:
	$(PYTHON) -m tools.engineering.revision "$(DESIGN)"
	$(MAKE) v8 DESIGN="$(DESIGN)"

v10-check:
	$(MAKE) sync-check DESIGN="$(DESIGN)"
	$(PYTHON) tools/engineering/advice.py onehot --compare both >/dev/null

# Hardware and paid compute are explicit targets. The offline build never opens a network connection.
v10-coverage:
	$(PYTHON) tools/engineering/coverage_run.py "$(SOURCE)" "$(OUTPUT)"

v10-gate:
	$(PYTHON) tools/engineering/runner.py gate "$(SOURCE)" "$(OUTPUT)" --project "$(PROJECT)" --zone "$(ZONE)" --target "$(WORKER)" --manage-vm

v10-board:
	$(PYTHON) tools/engineering/runner.py kv260 "$(SOURCE)" "$(OUTPUT)" --target "$(BOARD)" --prompt

.PHONY: v101-check
v101-check: v10-check
	$(PYTHON) tools/physical/capture.py "$(DESIGN)" --check
