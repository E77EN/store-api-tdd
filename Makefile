.PHONY: install test run clean

install:
	poetry install

test:
	poetry run pytest -v

test-cov:
	poetry run pytest --cov=store --cov-report=html

run:
	poetry run uvicorn store.main:app --reload --host 0.0.0.0 --port 8000

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

