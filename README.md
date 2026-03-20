Project: habit_tracker

Summary
---
A small CLI tool to store habits and their completion logs in PostgreSQL. Minimal features: add, update, delete habits and record completions in a separate logs table.

Quick start
---
1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.\.venv\Scripts\activate   # Windows
python -m pip install -r requirements.txt
```

2. Create a local `.env` file and add your database connection strings.

- Recommended (copy the example and edit):

```cmd
copy .env.example .env
notepad .env
```

Open `.env` in an editor and replace placeholders with your real values.

- Format to use (replace angle-bracketed parts):

```
DATABASE_URL=postgresql+psycopg2://<DB_USER>:<DB_PASSWORD>@<DB_HOST>:<DB_PORT>/<DB_NAME>
DATABASE_URL_LOGS=postgresql+psycopg2://<DB_USER>:<DB_PASSWORD>@<DB_HOST>:<DB_PORT>/<DB_LOGS_NAME>
```

- Example (do not use in production):

```
DATABASE_URL=postgresql+psycopg2://postgres:your_password@localhost:5432/habits
DATABASE_URL_LOGS=postgresql+psycopg2://postgres:your_password@localhost:5432/habits_logs
```

- Alternative: set environment variables in Windows (persists for the user):

```cmd
setx DATABASE_URL "postgresql+psycopg2://user:pass@host:5432/dbname"
setx DATABASE_URL_LOGS "postgresql+psycopg2://user:pass@host:5432/logs_db"
```

Note: `setx` requires opening a new shell session to take effect. Using `.env` and a local editor is simplest for development.

Edit `.env` locally. Do not commit this file.

3. Initialize the database and start the CLI:

```cmd
python main.py
```

CLI examples
---
Add a habit:

```cmd
python main.py add "Morning run" "Run 30 minutes" 7
```

List habits:

```cmd
python main.py list
```

Mark a habit as completed (by id):

```cmd
python main.py complete 1
```

View completion logs:

```cmd
python main.py logs
```

Files and structure
---
- `main.py` — entry point, DB initialization and Typer CLI.
- `data/connection_to_db.py` — operations on the `habits` table.
- `data/conn_to_db_logs.py` — operations on the `habits_logs` table.
- `functions/` — CLI command implementations.
- `models/habit.py` — simple data model.

Environment variables
---

- `DATABASE_URL` — DB connection string for habits.
- `DATABASE_URL_LOGS` — DB connection string for logs (can be the same database).


