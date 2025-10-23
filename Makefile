.PHONY: install fmt lint test clean

        install:
	pip install -U pip
	pip install -e .[dev]
	pre-commit install

        fmt:
	black .
	isort .

        lint:
	flake8 .
	mypy

        test:
	pytest

        clean:
	rm -rf .pytest_cache .mypy_cache build dist *.egg-info htmlcov .coverage
