from data.conn_to_db_logs import get_all_logs_by_name

def calculate_habit_stats(habit_name: str):
    logs = get_all_logs_by_name(habit_name)

    if not logs:
        print(f"Нет данных для привычки '{habit_name}'.")
        return

    total_completions = len(logs)
    print(f"Привычка '{habit_name}' была выполнена {total_completions} раз.")