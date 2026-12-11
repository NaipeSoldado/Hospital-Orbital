PYTHON ?= python3

.PHONY: build validate check graph

build validate check graph:
	$(PYTHON) scripts/tasks.py $@
