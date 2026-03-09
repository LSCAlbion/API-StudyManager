# 📚 StudyManager API

Uma API RESTful robusta desenvolvida para o gerenciamento de alunos, cursos e matrículas, aplicando rigorosamente os princípios de **Clean Architecture** e **Clean Code**.

---

## 🏗️ Justificativa da Arquitetura (Clean Architecture)

O projeto foi organizado separando claramente as responsabilidades para garantir um código escalável, testável e de fácil manutenção. A camada de `controllers` lida exclusivamente com o tráfego HTTP (requisições e respostas padronizadas); a camada de `services` blinda e centraliza todas as regras de negócio (como impedir e-mails duplicados ou matrículas repetidas); a camada de `repositories` abstrai o acesso direto ao banco de dados; e as `entities` e `schemas` separam a modelagem das tabelas da validação rigorosa dos dados de entrada e saída. Dessa forma, as regras de negócio não ficam acopladas a frameworks externos ou detalhes de infraestrutura.

---

## ⚙️ Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework Web:** FastAPI
* **ORM:** SQLAlchemy
* **Validação de Dados:** Pydantic
* **Banco de Dados:** SQLite (para facilitar a execução e testes locais)

---

## 📂 Estrutura de Pastas

```text
app/
 ├ controllers/    # Endpoints da API (Tratamento HTTP)
 ├ services/       # Regras de negócio da aplicação
 ├ repositories/   # Comunicação e queries com o banco de dados
 ├ entities/       # Modelos SQLAlchemy (Tabelas do BD)
 ├ schemas/        # Modelos Pydantic (Validação de I/O)
 ├ infrastructure/ # Configurações de banco e conexão
 ├ utils/          # Funções utilitárias (Padronização JSON)
 └ main.py         # Arquivo de inicialização do FastAPI

 🧪 Como Testar (Passo a Passo Simples)
Ligue a API:
No terminal, digite: uvicorn app.main:app --reload

Abra o Painel:
Acesse no navegador: http://127.0.0.1:8000/docs

Siga a ordem de testes:

1º - Criar Usuário: Vá em POST /users, clique em Try it out, coloque um nome e e-mail e clique em Execute.

2º - Criar Curso: Vá em POST /courses, clique em Try it out, preencha os dados do curso e clique em Execute.

3º - Matricular: Vá em POST /enrollments, coloque o user_id: 1 e course_id: 1 e clique em Execute.

4º - Ver Resultado: Vá em GET /users/{id}/courses, coloque o id: 1 e clique em Execute. Você verá o usuário e seus cursos matriculados.