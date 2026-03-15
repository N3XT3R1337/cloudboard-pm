.PHONY: help install dev backend frontend test lint seed docker-up docker-down clean

help:
	@echo "Available commands:"
	@echo "  make install    - Install all dependencies"
	@echo "  make dev        - Run both backend and frontend"
	@echo "  make backend    - Run backend server"
	@echo "  make frontend   - Run frontend dev server"
	@echo "  make test       - Run all tests"
	@echo "  make seed       - Seed database with sample data"
	@echo "  make docker-up  - Start with Docker Compose"
	@echo "  make docker-down- Stop Docker containers"
	@echo "  make clean      - Clean generated files"

install:
	cd backend && pip install -r requirements.txt
	cd frontend && npm install

dev:
	make backend & make frontend

backend:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd frontend && npm run dev

test:
	cd backend && python -m pytest tests/ -v

seed:
	cd backend && python -m app.seed

docker-up:
	docker-compose up --build -d

docker-down:
	docker-compose down

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf backend/.pytest_cache
	rm -rf frontend/dist
