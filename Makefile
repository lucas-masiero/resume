PYTHON ?= python3

.DEFAULT_GOAL := build
.PHONY: build check test pdf all

build:
	$(PYTHON) scripts/resume.py build

check:
	$(PYTHON) scripts/resume.py check

test:
	$(PYTHON) -m unittest discover -s tests

pdf: build
	$(PYTHON) scripts/resume.py check
	$(PYTHON) -m unittest discover -s tests
	$(PYTHON) scripts/resume.py pdf

all: pdf
