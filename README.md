# User API
API para gerenciamento de usuários com operações CRUD completas.

## Estrutura do Projeto
```bash
user-api/
├── mock-users.json          # Dados mockados dos usuários
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicação FastAPI principal
│   ├── controllers/         # Rotas e endpoints
│   │   ├── __init__.py
│   │   └── user_controller.py
│   ├── services/           # Lógica de negócio
│   │   ├── __init__.py
│   │   └── user_service.py
│   └── repositories/       # Acesso a dados
│       ├── __init__.py
│       └── user_repository.py
└── requirements.txt
```

## Executando a API

1. Clone o repositório:

```bash
git clone https://github.com/WictorLopes/user-api.git
cd user-api
``` 

2. Instale as dependências:
```bash
pip install -r requirements.txt
``` 

3. Execute a aplicação:
```bash
python -m uvicorn app.main:app --reload
``` 

4. Acesse no navegador para ver se está rodando normalmente:
```bash
http://127.0.0.1:8000/
``` 

## Informações gerais

1. Com a API rodando localmente você pode acessar: 
```bash
Documentação Swagger: http://localhost:8000/docs
Documentação ReDoc: http://localhost:8000/redoc
``` 

2. A API usa dados mock em memória, alterações não são persistidas no arquivo JSON.
3. CORS está habilitado para todos os domínios

