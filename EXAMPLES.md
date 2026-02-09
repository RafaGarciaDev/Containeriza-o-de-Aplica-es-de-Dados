# Exemplos de Uso da API

## Configuração

```bash
# URL base da API
API_URL="http://localhost:8000"
```

## 1. Health Check

```bash
curl -X GET "$API_URL/health"
```

Resposta:
```json
{
  "status": "healthy",
  "services": {
    "database": "healthy",
    "redis": "healthy"
  }
}
```

## 2. Criar Registros

### Criar um único registro
```bash
curl -X POST "$API_URL/api/v1/data" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Produto A",
    "value": 299.99,
    "category": "vendas",
    "description": "Produto de alta qualidade"
  }'
```

### Criar múltiplos registros (script bash)
```bash
#!/bin/bash
for i in {1..10}; do
  curl -X POST "$API_URL/api/v1/data" \
    -H "Content-Type: application/json" \
    -d "{
      \"name\": \"Item $i\",
      \"value\": $((RANDOM % 1000)),
      \"category\": \"vendas\",
      \"description\": \"Descrição do item $i\"
    }"
  echo ""
done
```

## 3. Listar Registros

### Listar todos (primeira página)
```bash
curl -X GET "$API_URL/api/v1/data"
```

### Com paginação
```bash
# Página 2, 20 itens por página
curl -X GET "$API_URL/api/v1/data?page=2&page_size=20"
```

### Filtrar por categoria
```bash
curl -X GET "$API_URL/api/v1/data?category=vendas"
```

## 4. Buscar Registro por ID

```bash
curl -X GET "$API_URL/api/v1/data/1"
```

## 5. Atualizar Registro

```bash
curl -X PUT "$API_URL/api/v1/data/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Produto A (Atualizado)",
    "value": 349.99
  }'
```

## 6. Deletar Registro

```bash
curl -X DELETE "$API_URL/api/v1/data/1"
```

## 7. Estatísticas

```bash
curl -X GET "$API_URL/api/v1/data/stats/summary"
```

Resposta:
```json
{
  "total_records": 105,
  "average_value": 456.78,
  "max_value": 999.99,
  "min_value": 10.50,
  "unique_categories": 5
}
```

## 8. Usando Python

### Instalação
```bash
pip install requests
```

### Script Python
```python
import requests
import json

API_URL = "http://localhost:8000"

# Criar registro
def create_record(name, value, category):
    response = requests.post(
        f"{API_URL}/api/v1/data",
        json={
            "name": name,
            "value": value,
            "category": category
        }
    )
    return response.json()

# Listar registros
def list_records(page=1, page_size=10):
    response = requests.get(
        f"{API_URL}/api/v1/data",
        params={"page": page, "page_size": page_size}
    )
    return response.json()

# Buscar por ID
def get_record(record_id):
    response = requests.get(f"{API_URL}/api/v1/data/{record_id}")
    return response.json()

# Atualizar registro
def update_record(record_id, **kwargs):
    response = requests.put(
        f"{API_URL}/api/v1/data/{record_id}",
        json=kwargs
    )
    return response.json()

# Deletar registro
def delete_record(record_id):
    response = requests.delete(f"{API_URL}/api/v1/data/{record_id}")
    return response.status_code == 204

# Estatísticas
def get_stats():
    response = requests.get(f"{API_URL}/api/v1/data/stats/summary")
    return response.json()

# Exemplo de uso
if __name__ == "__main__":
    # Criar
    record = create_record("Teste Python", 123.45, "teste")
    print(f"Criado: {record}")
    
    # Listar
    records = list_records()
    print(f"Total de registros: {records['total']}")
    
    # Estatísticas
    stats = get_stats()
    print(f"Estatísticas: {stats}")
```

## 9. Usando JavaScript/Node.js

```javascript
const axios = require('axios');

const API_URL = 'http://localhost:8000';

// Criar registro
async function createRecord(name, value, category) {
  const response = await axios.post(`${API_URL}/api/v1/data`, {
    name,
    value,
    category
  });
  return response.data;
}

// Listar registros
async function listRecords(page = 1, pageSize = 10) {
  const response = await axios.get(`${API_URL}/api/v1/data`, {
    params: { page, page_size: pageSize }
  });
  return response.data;
}

// Exemplo de uso
(async () => {
  try {
    const record = await createRecord('Teste JS', 99.99, 'teste');
    console.log('Criado:', record);
    
    const records = await listRecords();
    console.log('Total:', records.total);
  } catch (error) {
    console.error('Erro:', error.message);
  }
})();
```

## 10. Testando Performance

### Apache Bench
```bash
# 1000 requisições, 10 concorrentes
ab -n 1000 -c 10 http://localhost:8000/api/v1/data
```

### wrk
```bash
# 30 segundos, 10 threads, 100 conexões
wrk -t10 -c100 -d30s http://localhost:8000/api/v1/data
```

## 11. Monitoramento

### Métricas Prometheus
```bash
curl http://localhost:8000/metrics
```

### Verificar cache Redis
```bash
docker-compose exec redis redis-cli -a redispass
> KEYS *
> GET data_list:1:10:None
```

## 12. ETL Pipeline

### Executar manualmente
```bash
docker-compose exec etl python pipeline.py
```

### Ver logs do ETL
```bash
docker-compose logs -f etl
```

## Troubleshooting

### Erro de conexão
```bash
# Verificar se os serviços estão rodando
docker-compose ps

# Ver logs
docker-compose logs -f api
```

### Resetar dados
```bash
# Parar e remover volumes
docker-compose down -v

# Recriar
docker-compose up -d
```
