# 🔐 Projeto FastAPI + Autenticação + Supabase (PostgreSQL)

Este é o segundo projeto prático do módulo de **APIs com FastAPI**, com foco em autenticação de usuários.  
Diferente do projeto anterior que usava SQLite ou JSON, aqui conectamos com um **banco real PostgreSQL hospedado no Supabase**, simulando um cenário mais próximo do mercado.

---

## 🚀 Como executar

1. **Clone o repositório** e navegue até a pasta do projeto.

2. **Crie um ambiente virtual** e ative-o:

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Instale as dependências**:

   ```bash
   pip install fastapi uvicorn sqlalchemy python-dotenv psycopg2
   ```

4. **Crie um arquivo `.env`** na raiz do projeto e adicione sua string de conexão do Supabase PostgreSQL:

   ```
   DATABASE_URL=postgresql://postgres:SUA_SENHA@db.XXXXXXXX.supabase.co:5432/postgres
   ```

   > ⚠️ Lembre-se: **não use `@` na senha** ou encode com `%40`.

5. **Execute o servidor**:

   ```bash
   uvicorn main:app --reload
   ```

6. **Acesse a documentação interativa**:

   - Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## ✅ Funcionalidades disponíveis

| Método | Rota        | Descrição                                 |
|--------|-------------|---------------------------------------------|
| POST   | `/cadastro` | Cadastra um novo usuário                   |
| POST   | `/login`    | Valida login e retorna um token aleatório |

---

## 🧠 Estrutura de tabelas (PostgreSQL)

### 📄 Pessoa

- `id` → chave primária
- `nome` → nome do usuário
- `email` → email único
- `senha` → senha em texto plano (não criptografada)

### 🔑 Tokens

- `id` → chave primária
- `id_pessoa` → chave estrangeira para Pessoa
- `token` → string gerada automaticamente no login
- `data` → data e hora do login

---

## 📂 Organização dos arquivos

| Arquivo      | Função                                                       |
|--------------|--------------------------------------------------------------|
| `models.py`  | Contém os modelos das tabelas e conexão com o Supabase       |
| `main.py`    | Define as rotas da API (cadastro e login)                    |
| `.env`       | Contém a variável `DATABASE_URL` com a URL de conexão segura |

---

## 📌 Observações

- Este projeto **simula autenticação básica** (sem criptografia, sem JWT).
- O banco é **real e remoto**, hospedado no Supabase.
- Os tokens são armazenados e atualizados na tabela `Tokens`.
- Ideal para praticar conceitos reais de **persistência de dados e autenticação simples**.

---

👨‍💻 Projeto desenvolvido durante os estudos com FastAPI + SQLAlchemy + Supabase.