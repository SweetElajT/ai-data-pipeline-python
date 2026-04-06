PYTHON=python
PIP=$(PYTHON) -m pip

.PHONY: setup run test lint

setup:
	$(PIP) install -U pip
	$(PIP) install -e .[dev]

run:
	$(PYTHON) src/run_pipeline.py

test:
	pytest -q

lint:
	ruff check src tests
