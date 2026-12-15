PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
RESUMY ?=
ENGINE = $(if $(RESUMY),--resumy "$(RESUMY)")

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
	$(PYTHON) scripts/resume.py pdf $(ENGINE)

.PHONY: cv setup
cv all: pdf

setup:
	uv venv --allow-existing .venv
	uv pip install --python .venv/bin/python -r requirements.txt
