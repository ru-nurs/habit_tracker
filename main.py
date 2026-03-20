
import typer
from functions.habit_functions import all_commands
from data.connection_to_db import main as db_setup


app = typer.Typer()
all_commands(app)


if __name__ == "__main__":
    db_setup()
    app()
