import typer
from models.habit import Habit, user_serializer
import time
from data.connection_to_db import save_habit_to_db, delete_habit, get_name_by_id, list_habits, update_habit
from data.conn_to_db_logs import complete_habit, list_habit_logs
from functions.stats import calculate_habit_stats

def all_commands(app: typer.Typer):

    @app.command()
    def add(name: str, description: str, frequency: int):
        date = time.strftime("%d.%m.%Y %H:%M", time.localtime())
        habit = Habit(name, description, frequency, date)

        save_habit_to_db(**user_serializer(habit))

    @app.command(name="list")
    def _list():
        l = list_habits()
        for habit in l:
            print(f"ID: {habit[0]}, Name: {habit[1]}, Description: {habit[2]}, Frequency: {habit[3]}, Date Added: {habit[4]}")

    @app.command()
    def update(habit_id: int, name: str, description: str, frequency: int):
        update_habit(habit_id, name, description, frequency)
        print(f"Habit with name {name} has been updated.")


    @app.command()
    def delete(id: int):
        delete_habit(id)
        print(f"Habit with ID {id} has been deleted.")


    @app.command()
    def complete(id: int):
        date = time.strftime("%d.%m.%Y %H:%M", time.localtime())
        habit_name = get_name_by_id(id)
        complete_habit(id, habit_name, date)
        print(f"Habit with ID {id} has been marked as completed.")

    @app.command()
    def logs():
        habit_logs = list_habit_logs()
        for log in habit_logs:
            print(log)

    @app.command()
    def stats(habit_name: str):
        calculate_habit_stats(habit_name)


