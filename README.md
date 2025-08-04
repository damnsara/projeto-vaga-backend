
# ACMEVita API

API REST construída com **FastAPI**, **SQLAlchemy** e **SQLite** para gerenciamento de departamentos, colaboradores e dependentes.

---

## Requisitos

- Python 3.9+
- pip

---

## Instalação e Configuração

1. **Clone o repositório:**

git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

2. **Crie e ative um ambiente virtual:**

python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate       # Windows

3. **Instale as dependências:**

pip install -r requirements.txt

## Executando a API

Rodar na linha de comando: uvicorn app.main:app --reload

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Redoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🛠️ Endpoints

### Departamentos
- `POST /departments/` – Criar novo departamento
- `GET /departments/` – Listar todos os departamentos

### Colaboradores
- `POST /collaborators/` – Criar novo colaborador
- `GET /collaborators/` – Listar todos os colaboradores

### Dependentes
- `POST /collaborators/{collaborator_id}/dependents/` – Criar dependente associado a um colaborador

---

## Testes

1. Crie o arquivo `test_main.py` (já incluído no projeto).
2. Execute os testes com: pytest test_main.py

> Os testes usam um banco SQLite de teste (`test_api.db`) isolado do banco principal.

---

## Estrutura do Projeto

```
.
├── crud.py                # Funções de acesso ao banco
├── database.py            # Configuração do banco e modelos
├── main.py                # Endpoints da API
├── schemas.py             # Schemas Pydantic
├── test_main.py           # Testes automatizados
└── requirements.txt       # Dependências do projeto
```

---

## Melhorias Futuras

- Autenticação com JWT ou OAuth2
- Paginação e ordenação de resultados
- Testes com fixtures e cobertura
- Deploy com Docker e Render/Heroku
