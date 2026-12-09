# Como funciona a pasta 2P_SQLAlchemy-main

Este projeto é um **gestor de tarefas e utilizadores** que corre no terminal.
Guarda tudo numa base de dados (SQLite) e usa o **SQLAlchemy** para falar com ela a partir do Python.

---

## 1. A ideia geral (do zero)

### O que é uma base de dados?
Um sítio onde guardamos informação organizada em **tabelas** (como folhas de Excel).
Neste projeto temos duas tabelas:

| Tabela  | O que guarda                                          |
|---------|-------------------------------------------------------|
| `users` | Utilizadores (nome, cargo, se está ativo, se é admin) |
| `tasks` | Tarefas (descrição, duração, data de início, estado)  |

Cada tarefa pertence a um utilizador. Essa ligação chama-se **chave estrangeira** (foreign key):
a coluna `user` da tarefa guarda o `id` de um utilizador.
Por isso **não se pode criar uma tarefa para um utilizador que não existe**.

### O que é o SQLAlchemy?
É um **ORM**. Em vez de escrevermos SQL à mão (`INSERT INTO ...`), escrevemos classes Python
e o SQLAlchemy converte tudo para SQL.

- A classe `Task` representa a tabela `tasks`.
- Um objeto `Task(...)` representa **uma linha** dessa tabela.

### O que é o Alembic?
Uma ferramenta que **cria e atualiza as tabelas** na base de dados a partir das classes
(chama-se "migração"). Só é preciso usar quando se muda a estrutura das tabelas.

---

## 2. Onde está cada coisa

```
2P_SQLAlchemy-main/
├── main.py              <- O MENU. É este ficheiro que se executa.
├── models.py            <- Define as tabelas (User e Task) e a ligação à base de dados.
├── resources_users.py   <- Funções para criar/listar/editar/apagar utilizadores.
├── resources_tasks.py   <- Funções para criar/listar/editar/apagar tarefas.
├── tasks.db             <- A base de dados (ficheiro SQLite). Aqui ficam os dados.
├── alembic/             <- Configuração das migrações (criação das tabelas).
│   ├── env.py           <- Liga o Alembic aos nossos modelos.
│   └── versions/        <- Ficheiros de migração (ex.: "Create tables").
├── alembic.ini          <- Configuração do Alembic (indica qual é a base de dados).
├── requirements.txt     <- Lista dos módulos Python necessários.
├── README.md            <- Notas e comandos úteis.
├── .gitignore           <- Ficheiros que o Git deve ignorar (venv, tasks.db...).
└── venv/                <- Ambiente virtual com os módulos instalados.
```

---

## 3. Ficheiro a ficheiro

### `models.py` — a base de tudo
- `db = create_engine("sqlite:///tasks.db")` cria a **ligação** à base de dados `tasks.db`.
- `Base = declarative_base()` é a classe-mãe de todas as tabelas.
- `PRAGMA foreign_keys=ON` liga as chaves estrangeiras (o SQLite tem-nas desligadas por defeito).
- `class User` e `class Task` descrevem as colunas de cada tabela.

Colunas de `User`: `id`, `username`, `position`, `active`, `admin`.
Colunas de `Task`: `id`, `task`, `duration`, `start_date`, `user`, `state` (por defeito `"pending"`).

### `resources_users.py` — operações com utilizadores
| Função                | O que faz                                                     |
|-----------------------|---------------------------------------------------------------|
| `register_user(u)`    | Cria um utilizador (recusa se o nome já existir).             |
| `list_users()`        | Devolve a lista de utilizadores.                              |
| `edit_user(...)`      | Altera os dados de um utilizador.                             |
| `delete_user(id)`     | Apaga um utilizador (recusa se ele ainda tiver tarefas).      |

Cada função abre uma **sessão** (`Session()`), faz o trabalho e fecha.
Se algo correr mal, faz `rollback()` (desfaz) e mostra o erro.

### `resources_tasks.py` — operações com tarefas
| Função                  | O que faz                                              |
|-------------------------|--------------------------------------------------------|
| `register_task(tsk)`    | Cria uma tarefa (verifica se o utilizador existe).     |
| `list_tasks()`          | Devolve a lista de tarefas.                            |
| `edit_task(id, novo)`   | Altera uma tarefa.                                     |
| `delete_task(id)`       | Apaga uma tarefa.                                      |

Aqui existe um **decorador** chamado `manage_session`. Ele é colocado em cima de cada função
(`@manage_session`) e trata do trabalho repetitivo:
1. abre a sessão e entrega-a à função;
2. se correu bem, faz `commit()` (grava);
3. se deu erro, faz `rollback()`, mostra `Error: ...` e devolve `None`.

### `main.py` — o menu
É o único ficheiro que se corre. Mostra um menu com `input()` e chama as funções acima:

```
=== MENU ===
1 - Tasks | 2 - Users | 0 - Exit
```

Dentro de cada submenu: **1 Criar | 2 Listar | 3 Editar | 4 Apagar | 0 Voltar**.

- Datas escrevem-se assim: `2026-12-30 10:00`
- Para criar uma tarefa é preciso o **ID de um utilizador que exista**.

---

## 4. Como tudo se liga (o caminho de um pedido)

Exemplo: criar uma tarefa no menu.

```
main.py                 pede os dados ao utilizador e cria Task(...)
   │
   ▼
resources_tasks.py      register_task() abre a sessão, verifica o utilizador, faz add()
   │
   ▼
models.py               a classe Task + a ligação "db" sabem como falar com a base de dados
   │
   ▼
tasks.db                a linha fica gravada no ficheiro
```

---

## 5. Como usar

1. Entrar na pasta (importante, porque a base de dados é `tasks.db` relativo à pasta atual):
   ```
   cd 2P_SQLAlchemy-main
   ```
2. Ativar o ambiente virtual:
   ```
   . venv/bin/activate
   ```
3. Instalar os módulos (só se for preciso):
   ```
   pip install -r requirements.txt
   ```
4. Correr o programa:
   ```
   python main.py
   ```

### Criar as tabelas de raiz (só se `tasks.db` não existir ou estiver vazio)
```
alembic upgrade head
```

### Se mudares as colunas em `models.py`
```
alembic revision --autogenerate -m "descrição da mudança"
alembic upgrade head
```

---

## 6. Erros comuns

| Erro                                          | Causa                                                                 |
|-----------------------------------------------|-----------------------------------------------------------------------|
| `FOREIGN KEY constraint failed`               | Usaste um ID de utilizador que não existe.                            |
| `no such table: tasks`                        | Estás a usar um `tasks.db` vazio (pasta errada). Corre `alembic upgrade head` ou entra na pasta certa. |
| `'NoneType' object is not iterable`           | A função falhou e devolveu `None`. Vê a linha `Error: ...` acima.     |
| `ValueError: time data ... does not match`    | A data não está no formato `AAAA-MM-DD HH:MM`.                        |
| `invalid literal for int()`                   | Escreveste texto onde era esperado um número.                         |
