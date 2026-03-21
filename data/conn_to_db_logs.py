from sqlalchemy import create_engine, text
import sys
import os
from dotenv import load_dotenv


load_dotenv()

DB_URL = os.getenv('DATABASE_URL_LOGS')


def do_engine():
    if not DB_URL:
        print("DATABASE_URL_LOGS не задан. Создайте файл '.env' в корне проекта с переменной DATABASE_URL_LOGS или экспортируйте её в окружение.")
        print("Пример строки в .env:\nDATABASE_URL_LOGS=postgresql+psycopg2://user:password@host:5432/habits_logs")
        sys.exit(1)

    try:
        engine = create_engine(DB_URL, future=True)
        return engine
    except Exception as e:
        print('Ошибка при создании engine SQLAlchemy:', e)
        sys.exit(1)


def ensure_table_exists(engine):
    try:
        with engine.begin() as connection:
            connection.execute(text('''
                CREATE TABLE IF NOT EXISTS public.habits_logs (
                    id SERIAL PRIMARY KEY,
                    habit_id INTEGER NOT NULL,
                    habit_name TEXT NOT NULL,
                    completion_date TEXT NOT NULL
                )
            '''))
    except Exception as e:
        print('Ошибка при создании таблицы (ensure_table_exists):', e)
        raise


def main():
    engine = do_engine()

    try:
        ensure_table_exists(engine)
    except Exception:
        sys.exit(1)

def complete_habit(habit_id: int, habit_name: str, completion_date: str):
    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            conn.execute(
                text("""
                INSERT INTO public.habits_logs 
                (habit_id, habit_name, completion_date)
                VALUES (:habit_id, :habit_name, :completion_date)
            """), {'habit_id': habit_id, 'habit_name': habit_name, 'completion_date': completion_date},)
    except Exception as e:
        print('Ошибка при записи в таблицу habits_logs (complete_habit):', e)
        sys.exit(1)



def list_habit_logs():
    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            result = conn.execute(text(
                "SELECT habit_id, habit_name, completion_date FROM public.habits_logs ORDER BY habit_id, habit_name, completion_date"))
            logs = result.fetchall()
            return logs

    except Exception as e:
        print('Ошибка при получении данных из таблицы habits_logs (list_habit_logs):', e)
        sys.exit(1)

def get_all_logs_by_name(habit_name: str):
    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            result = conn.execute(text(
                "SELECT habit_id, habit_name, completion_date FROM public.habits_logs WHERE habit_name = :habit_name ORDER BY completion_date"), {'habit_name': habit_name})
            logs = result.fetchall()
            return logs

    except Exception as e:
        print('Ошибка при получении данных из таблицы habits_logs (get_all_logs_by_name):', e)
        sys.exit(1)

