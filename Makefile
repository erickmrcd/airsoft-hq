.PHONY: dev down build test test-e2e lint typecheck format-check docker-config

dev:
	docker compose up --build

down:
	docker compose down

build:
	docker compose build

test:
	pnpm test
	cd apps/api && uv run pytest

test-e2e:
	pnpm test:e2e

lint:
	pnpm lint
	cd apps/api && uv run ruff check .
	cd apps/api && uv run mypy app

typecheck:
	pnpm typecheck

format-check:
	cd apps/api && uv run ruff format --check .

docker-config:
	docker compose config --quiet
