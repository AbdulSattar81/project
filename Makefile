APP_IMAGE ?= devops-playground:local

.PHONY: test run build compose-up compose-down devops-up devops-down k8s-local-apply

test:
	python3 -m unittest discover -s tests

run:
	python3 app/server.py

build:
	docker build -t $(APP_IMAGE) .

compose-up:
	docker compose up --build

compose-down:
	docker compose down

devops-up:
	docker compose -f docker-compose.devops.yml up -d --build

devops-down:
	docker compose -f docker-compose.devops.yml down

k8s-local-apply:
	kubectl apply -f k8s/namespace.yaml
	kubectl apply -f k8s/deployment-local.yaml
	kubectl apply -f k8s/service.yaml
