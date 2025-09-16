.PHONY: help up down build migrate seed qrs test clean logs shell

help:
	@echo "Available commands:"
	@echo "  up       - Start all services with Docker Compose"
	@echo "  down     - Stop all services"
	@echo "  build    - Build the Docker images"
	@echo "  migrate  - Run Django migrations"
	@echo "  seed     - Load seed data"
	@echo "  qrs      - Generate QR codes"
	@echo "  test     - Run tests"
	@echo "  clean    - Clean up Docker volumes and images"
	@echo "  logs     - Show logs from backend service"
	@echo "  shell    - Open Django shell"

up:
	docker-compose up -d

down:
	docker-compose down

build:
	docker-compose build

migrate:
	docker-compose exec backend python manage.py migrate

seed:
	docker-compose exec backend python manage.py seed_data

qrs:
	docker-compose exec backend python manage.py generate_qrs

test:
	docker-compose exec backend python manage.py test

clean:
	docker-compose down -v
	docker system prune -f

logs:
	docker-compose logs -f backend

shell:
	docker-compose exec backend python manage.py shell