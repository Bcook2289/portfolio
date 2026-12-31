# FIRST RUN source .venv/bin/activate

.PHONY: dev

dev:
	python -m uvicorn app.main:app --reload

test: 
	python -m pytest

migrate:
	alembic upgrade head