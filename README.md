# 🐳 Containerização de Aplicações de Dados

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)

Projeto completo demonstrando containerização de aplicações de dados com Docker, incluindo orquestração de múltiplos serviços, ETL pipeline, API REST e dashboard de monitoramento.

## 📋 Sobre o Projeto

Este projeto implementa uma arquitetura completa de dados containerizada, incluindo:

- **PostgreSQL**: Banco de dados relacional
- **Redis**: Cache e message broker
- **API REST**: FastAPI para operações CRUD
- **ETL Pipeline**: Processamento batch de dados
- **Prometheus + Grafana**: Monitoramento e métricas
- **Nginx**: Reverse proxy e load balancer

## 🏗️ Arquitetura

```
┌─────────────┐
│   Nginx     │ (Reverse Proxy)
└──────┬──────┘
       │
       ├──────────┬──────────┬──────────┐
       │          │          │          │
   ┌───▼───┐  ┌──▼───┐  ┌───▼────┐ ┌──▼────┐
   │  API  │  │ ETL  │  │Grafana │ │Prome- │
   │       │  │      │  │        │ │theus  │
   └───┬───┘  └──┬───┘  └────────┘ └───────┘
       │         │
       ├─────────┼──────────┐
       │         │          │
   ┌───▼────┐ ┌─▼──────┐ ┌─▼─────┐
   │Postgres│ │ Redis  │ │ Volume│
   └────────┘ └────────┘ └───────┘
```

## 🚀 Tecnologias Utilizadas

- **Docker & Docker Compose**: Containerização e orquestração
- **Python 3.11**: Linguagem principal
- **FastAPI**: Framework web moderno e rápido
- **PostgreSQL 15**: Banco de dados relacional
- **Redis 7**: Cache e message queue
- **Prometheus**: Sistema de monitoramento
- **Grafana**: Visualização de métricas
- **Nginx**: Servidor web e proxy reverso

## 📦 Estrutura do Projeto

```
data-containerization-portfolio/
│
├── api/                      # API REST
│   ├── app/
│   │   ├── main.py          # Aplicação FastAPI
│   │   ├── models.py        # Modelos de dados
│   │   ├── database.py      # Configuração DB
│   │   └── routers/         # Endpoints
│   ├── Dockerfile
│   └── requirements.txt
│
├── etl/                      # Pipeline ETL
│   ├── pipeline.py          # Script principal
│   ├── Dockerfile
│   └── requirements.txt
│
├── nginx/                    # Reverse Proxy
│   └── nginx.conf
│
├── monitoring/               # Prometheus & Grafana
│   ├── prometheus.yml
│   └── grafana/
│       └── dashboards/
│
├── docker-compose.yml       # Orquestração
├── .env.example            # Variáveis de ambiente
├── .dockerignore
├── .gitignore
└── README.md
```

## 🔧 Pré-requisitos

- Docker 20.10+
- Docker Compose 2.0+
- Git

## 📥 Instalação e Execução

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/data-containerization-portfolio.git
cd data-containerization-portfolio
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
# Edite o arquivo .env com suas configurações
```

### 3. Inicie os containers

```bash
# Build e start de todos os serviços
docker-compose up --build -d

# Verificar status dos containers
docker-compose ps

# Ver logs
docker-compose logs -f
```

### 4. Acesse os serviços

- **API REST**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

## 📚 Uso da API

### Criar um registro

```bash
curl -X POST "http://localhost:8000/api/v1/data" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Exemplo",
    "value": 100,
    "category": "teste"
  }'
```

### Listar registros

```bash
curl "http://localhost:8000/api/v1/data"
```

### Buscar por ID

```bash
curl "http://localhost:8000/api/v1/data/1"
```

### Atualizar registro

```bash
curl -X PUT "http://localhost:8000/api/v1/data/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Exemplo Atualizado",
    "value": 200
  }'
```

### Deletar registro

```bash
curl -X DELETE "http://localhost:8000/api/v1/data/1"
```

## 🔄 Pipeline ETL

O pipeline ETL executa automaticamente a cada hora e realiza:

1. **Extract**: Coleta dados de fontes externas
2. **Transform**: Limpa e transforma os dados
3. **Load**: Carrega no PostgreSQL

Para executar manualmente:

```bash
docker-compose exec etl python pipeline.py
```

## 📊 Monitoramento

### Métricas disponíveis no Prometheus

- `api_requests_total`: Total de requisições
- `api_request_duration_seconds`: Duração das requisições
- `etl_pipeline_duration_seconds`: Tempo de execução do ETL
- `database_connections`: Conexões ativas no banco

### Dashboard Grafana

1. Acesse http://localhost:3000
2. Login: admin/admin
3. Navegue até Dashboards > Data Pipeline Overview

## 🧪 Testes

```bash
# Executar testes unitários
docker-compose exec api pytest

# Executar com cobertura
docker-compose exec api pytest --cov=app tests/

# Testes de integração
docker-compose exec api pytest tests/integration/
```

## 🛠️ Comandos Úteis

```bash
# Parar todos os containers
docker-compose down

# Parar e remover volumes (limpa dados)
docker-compose down -v

# Rebuild de um serviço específico
docker-compose up --build api

# Ver logs de um serviço
docker-compose logs -f api

# Executar comando em um container
docker-compose exec api bash

# Escalar serviços (múltiplas instâncias)
docker-compose up --scale api=3

# Ver uso de recursos
docker stats
```

## 🔐 Segurança

- Todas as senhas devem ser configuradas via variáveis de ambiente
- Não commite o arquivo `.env` no repositório
- Use secrets do Docker Swarm em produção
- Implemente rate limiting no Nginx
- Configure SSL/TLS para produção

## 🚀 Deploy em Produção

### Docker Swarm

```bash
# Inicializar swarm
docker swarm init

# Deploy da stack
docker stack deploy -c docker-compose.yml dataapp

# Verificar serviços
docker service ls
```

### Kubernetes

Veja o diretório `k8s/` para manifests Kubernetes.

## 📈 Performance

- **API**: ~1000 req/s em instância única
- **ETL**: Processa ~10k registros/minuto
- **Cache Hit Rate**: >85% com Redis
- **DB Connection Pool**: 20 conexões simultâneas

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👤 Autor

**Seu Nome**

- GitHub: [@seu-usuario](https://github.com/seu-usuario)
- LinkedIn: [seu-perfil](https://linkedin.com/in/seu-perfil)

## 🙏 Agradecimentos

- Docker Documentation
- FastAPI Community
- PostgreSQL Team

---

⭐ Se este projeto foi útil, considere dar uma estrela!
