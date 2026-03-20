from sqlalchemy import create_engine, text
import sys
import os
from dotenv import load_dotenv


load_dotenv()

DB_URL = os.getenv('DATABASE_URL')


def do_engine():
    if not DB_URL:
        print("DATABASE_URL не задан. Создайте файл '.env' в корне проекта с переменной DATABASE_URL или экспортируйте её в окружение.")
        print("Пример строки в .env:\nDATABASE_URL=postgresql+psycopg2://user:password@host:5432/dbname")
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
                CREATE TABLE IF NOT EXISTS public.habits (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT NOT NULL,
                    frequency INTEGER NOT NULL,
                    date TEXT NOT NULL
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


def save_habit_to_db(name, description, frequency, date):

    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            conn.execute(text("""
                INSERT INTO public.habits 
                (name, description, frequency, date) 
                VALUES (:name, :description, :frequency, :date)
            """), {"name": name, "description": description, "frequency": frequency, "date": date})
    except Exception as e:
        print('Ошибка при сохранении привычки в БД:', e)
        sys.exit(1)


def list_habits():

    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            res = conn.execute(text("""SELECT * FROM public.habits"""), {})
            row = res.fetchall()
            return row
    except Exception as e:
        print(e)



def delete_habit(user_id):

    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            res = conn.execute(text('DELETE FROM public.habits WHERE id = :id'), {"id": user_id})
            try:
                count = int(res.rowcount) if res.rowcount is not None else 0
            except Exception:
                count = 0
            return count
    except Exception as e:
        print('Ошибка при удалении привычки в БД:', e)
        sys.exit(1)



def update_habit(user_id, name=None, description=None, frequency=None):

    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            update_fields = []
            params = {"id": user_id}

            if name is not None:
                update_fields.append("name = :name")
                params["name"] = name
            if description is not None:
                update_fields.append("description = :description")
                params["description"] = description
            if frequency is not None:
                update_fields.append("frequency = :frequency")
                params["frequency"] = frequency

            if not update_fields:
                print("Нет полей для обновления.")
                return 0

            sql_query = f"UPDATE public.habits SET {', '.join(update_fields)} WHERE id = :id"
            res = conn.execute(text(sql_query), params)
            try:
                count = int(res.rowcount) if res.rowcount is not None else 0
            except Exception:
                count = 0
            return count
    except Exception as e:
        print('Ошибка при обновлении привычки в БД:', e)
        sys.exit(1)


def get_name_by_id(id):
    engine = do_engine()

    try:
        ensure_table_exists(engine)

        with engine.begin() as conn:
            res = conn.execute(text('SELECT name FROM public.habits WHERE id = :id'), {"id": id})
            row = res.fetchone()
            if row:
                return row[0]
            else:
                return None
    except Exception as e:
        print('Ошибка при получении имени по ID из БД:', e)
        sys.exit(1)