# Guia de Contribuição

Obrigado por considerar contribuir para este projeto! 🎉

## Como Contribuir

### 1. Fork e Clone

```bash
# Fork o projeto no GitHub
# Clone seu fork
git clone https://github.com/seu-usuario/data-containerization-portfolio.git
cd data-containerization-portfolio
```

### 2. Crie uma Branch

```bash
git checkout -b feature/minha-feature
# ou
git checkout -b fix/meu-fix
```

### 3. Configure o Ambiente

```bash
cp .env.example .env
docker-compose up --build -d
```

### 4. Faça suas Alterações

- Escreva código limpo e bem documentado
- Adicione testes quando apropriado
- Atualize a documentação se necessário

### 5. Teste suas Alterações

```bash
# Testes unitários
make test

# Testes com cobertura
make test-cov

# Verificar se os serviços estão funcionando
docker-compose ps
curl http://localhost:8000/health
```

### 6. Commit e Push

```bash
git add .
git commit -m "feat: adiciona nova funcionalidade X"
git push origin feature/minha-feature
```

### 7. Abra um Pull Request

- Vá para o repositório original no GitHub
- Clique em "New Pull Request"
- Selecione sua branch
- Descreva suas mudanças claramente

## Padrões de Código

### Python
- Siga a PEP 8
- Use type hints quando possível
- Docstrings para funções e classes

### Docker
- Mantenha as imagens leves
- Use multi-stage builds quando apropriado
- Documente variáveis de ambiente

### Commits
Siga o padrão Conventional Commits:

- `feat:` Nova funcionalidade
- `fix:` Correção de bug
- `docs:` Documentação
- `style:` Formatação
- `refactor:` Refatoração
- `test:` Testes
- `chore:` Manutenção

Exemplos:
```
feat: adiciona endpoint para exportar dados em CSV
fix: corrige erro de timeout no ETL
docs: atualiza instruções de instalação
```

## Estrutura do Projeto

```
data-containerization-portfolio/
├── api/              # FastAPI application
├── etl/              # ETL pipeline
├── nginx/            # Reverse proxy config
├── monitoring/       # Prometheus & Grafana
└── init-db/          # Database initialization
```

## Testes

### Executar Testes

```bash
# Todos os testes
make test

# Com cobertura
make test-cov

# Apenas um arquivo
docker-compose exec api pytest tests/test_main.py
```

### Escrever Testes

- Coloque testes em `api/tests/`
- Nomeie arquivos como `test_*.py`
- Use fixtures do pytest

## Dúvidas?

- Abra uma issue para discussão
- Consulte a documentação
- Entre em contato com os mantenedores

## Código de Conduta

- Seja respeitoso e inclusivo
- Aceite críticas construtivas
- Foque no que é melhor para a comunidade

Obrigado por contribuir! 🚀
