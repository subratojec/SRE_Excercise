.PHONY: help install run migrate makemigrations test lint clean
# Default target
help :
	@echo "Available commands:"
	@echo " make install                    Install Dependencies"
	@echo " make run 						Run FastAPI app"
	@echo " make migrate 					Apply Database migrations"
	@echo " make makemigrations 			Create new migration"
	@echo "make test 						Run unit tests"
	@echo "make clean 						Remove cache files"

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload

makemigrations:
	alembic revision --autogenerate -m "auto migration"

migrate:
	alembic upgrade head

test:
	pytest -v

clean:
	 find . -type d -name "__pycache__" -exec rm -rf {} +
	 find . -type d -name ".pytest_cache" -exec rm -rf {} +
