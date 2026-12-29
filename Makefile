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
