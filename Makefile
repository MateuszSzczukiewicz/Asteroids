.PHONY: run lint format type-check test check all

run:
	uv run python main.py

lint:
	uv run ruff check .

lint-fix:
	uv run ruff check --fix .

format:
	uv run ruff format .

type-check:
	uv run mypy .

test:
	uv run pytest

check: lint type-check test

all: format lint-fix type-check test
