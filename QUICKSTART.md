# Guia de Início Rápido

## Pré-requisitos

Certifique-se de ter instalado:
- Docker 20.10+
- Docker Compose 2.0+

## Instalação Rápida

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/data-containerization-portfolio.git
cd data-containerization-portfolio
```

### 2. Configure as variáveis de ambiente
```bash
cp .env.example .env
```

### 3. Inicie o projeto
```bash
make init
# ou
docker-compose up --build -d
```

### 4. Verifique se os serviços estão rodando
```bash
docker-compose ps
```

## Acessando os Serviços

| Serviço | URL | Credenciais |
|---------|-----|-------------|
| API REST | http://localhost:8000 | - |
| API Docs (Swagger) | http://localhost:8000/docs | - |
| Grafana | http://localhost:3000 | admin/admin |
| Prometheus | http://localhost:9090 | - |
| PgAdmin | http://localhost:5050 | admin@admin.com/admin |

## Testando a API

### Criar um registro
```bash
curl -X POST "http://localhost:8000/api/v1/data" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Teste",
    "value": 123.45,
    "category": "vendas",
    "description": "Registro de teste"
  }'
```

### Listar registros
```bash
curl "http://localhost:8000/api/v1/data"
```

### Ver estatísticas
```bash
curl "http://localhost:8000/api/v1/data/stats/summary"
```

## Comandos Úteis

```bash
# Ver logs
make logs

# Ver logs da API
make logs-api

# Executar ETL manualmente
make run-etl

# Acessar shell da API
make shell-api

# Acessar PostgreSQL
make shell-db

# Ver estatísticas de recursos
make stats

# Parar tudo
make down

# Limpar tudo (incluindo volumes)
make clean
```

## Próximos Passos

1. Explore a documentação interativa da API em http://localhost:8000/docs
2. Configure dashboards personalizados no Grafana
3. Ajuste o schedule do ETL em `etl/pipeline.py`
4. Personalize as métricas do Prometheus

## Problemas Comuns

### Porta já em uso
Se alguma porta estiver em uso, você pode alterar as portas no `docker-compose.yml`

### Containers não iniciam
```bash
# Ver logs detalhados
docker-compose logs -f

# Recriar containers
docker-compose down
docker-compose up --build -d
```

### Limpar tudo e recomeçar
```bash
make clean
make init
```

## Suporte

- Issues: https://github.com/seu-usuario/data-containerization-portfolio/issues
- Documentação completa: README.md
