# Developer entry points. Python tooling lives in tooling/ (uv project).
UV_RUN := uv run --project tooling

.PHONY: dev check lint test validate lock

dev:
	cd tooling && uv sync
	uvx pre-commit@4.7.0 install

lint:
	cd tooling && uv run ruff check . && uv run ruff format --check . && uv run mypy --strict

test:
	cd tooling && uv run pytest

validate:
	$(UV_RUN) aisd validate

lock:
	$(UV_RUN) aisd addons lock

check: lint test validate
