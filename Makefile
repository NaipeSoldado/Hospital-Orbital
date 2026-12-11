PYTHON ?= python3

.PHONY: build validate check

build validate check:
	$(PYTHON) scripts/tasks.py $@
