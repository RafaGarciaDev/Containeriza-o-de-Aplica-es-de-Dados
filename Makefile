.PHONY: help build up down restart logs clean test

help: ## Mostra esta mensagem de ajuda
	@echo "Comandos disponíveis:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

build: ## Build de todos os containers
	docker-compose build

up: ## Inicia todos os serviços
	docker-compose up -d

down: ## Para todos os serviços
	docker-compose down

restart: ## Reinicia todos os serviços
	docker-compose restart

logs: ## Mostra logs de todos os serviços
	docker-compose logs -f

logs-api: ## Mostra logs da API
	docker-compose logs -f api

logs-etl: ## Mostra logs do ETL
	docker-compose logs -f etl

ps: ## Lista containers em execução
	docker-compose ps

clean: ## Remove containers, volumes e imagens
	docker-compose down -v --rmi all

clean-volumes: ## Remove apenas os volumes
	docker-compose down -v

test: ## Executa testes da API
	docker-compose exec api pytest

test-cov: ## Executa testes com cobertura
	docker-compose exec api pytest --cov=app tests/

shell-api: ## Acessa shell do container da API
	docker-compose exec api bash

shell-etl: ## Acessa shell do container do ETL
	docker-compose exec etl bash

shell-db: ## Acessa shell do PostgreSQL
	docker-compose exec postgres psql -U datauser -d datadb

run-etl: ## Executa o pipeline ETL manualmente
	docker-compose exec etl python pipeline.py

stats: ## Mostra estatísticas de uso dos containers
	docker stats

init: build up ## Inicializa o projeto (build + up)
	@echo "Aguardando serviços ficarem prontos..."
	@sleep 10
	@echo "Projeto inicializado com sucesso!"
	@echo "API: http://localhost:8000"
	@echo "Docs: http://localhost:8000/docs"
	@echo "Grafana: http://localhost:3000 (admin/admin)"
	@echo "Prometheus: http://localhost:9090"
