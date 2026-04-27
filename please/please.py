#!/usr/bin/env python
import datetime
import json
import os
import random
import shutil
from os.path import expanduser

import typer
from rich.align import Align
from rich.console import Console
from rich.markdown import Markdown
from rich.rule import Rule
from rich.table import Table

app = typer.Typer()
console = Console()

COLOR_INFO = "cyan1 on purple3"
COLOR_SUCCESS = "black on green"
COLOR_WARNING = "bright_red on bright_white"
COLOR_ERROR = "black on bright_red"


def center_print(text, style: str = None, wrap: bool = False) -> None:
    """Print text with center alignment.

    Args:
        text (Union[str, Rule, Table]): object to center align
        style (str, optional): styling of the object. Defaults to None.
    """
    if wrap:
        width = shutil.get_terminal_size().columns // 2
    else:
        width = shutil.get_terminal_size().columns

    console.print(Align.center(text, style=style, width=width))


def write_config(data: dict) -> None:
    pass


def all_tasks_done() -> bool:
    pass


@app.command(short_help="Change name without resetting data")
def callme(name: str) -> None:
    pass


@app.command(short_help="Add a Task")
def add(task: str) -> None:
    pass

@app.command(short_help="Show once a day")
def daily(ctx: typer.Context) -> None:
    pass

@app.command(short_help="Deletes a Task")
def delete(index: int) -> None:
    pass


@app.command(short_help="Mark a task as done")
def do(index: int) -> None:
    pass


@app.command(short_help="Mark a task as undone")
def undo(index: int) -> None:
    pass


@app.command(short_help="Change task order")
def move(old_index: int, new_index: int):
    pass

@app.command(short_help="Edit task name")
def edit(index: int, new_name: str) -> None:
    pass

@app.command(short_help="Clean up tasks marked as done from the task list")
def clean() -> None:
    pass


@app.command(short_help="Toggle Time Format from 24 Hours to 12 Hours")
def changetimeformat() -> None:
    pass

@app.command(short_help="Set a custom file to fetch quotes")
def changequotes(quotes_file: str) -> None:
    #Check if file exists and it is a valid JSON
    pass


@app.command(short_help="Show all Tasks")
def showtasks() -> None:
    pass


def print_tasks(forced_print: bool = False) -> None:
    pass


def getquotes() -> dict:
    """Select a random quote.

    Returns:
        dict: quote with its metadata
    """
    pass


@app.command(short_help="Reset all data and run setup")
def setup() -> None:
    """Initialize the config file."""
    pass


@app.callback(invoke_without_command=True)
def show(ctx: typer.Context) -> None:
    """Greets the user."""
    pass


def main() -> None:
    """Load config file and program initialization."""
    global config_path
    config_path = os.path.join(expanduser("~"), ".config", "please")
    if not os.path.exists(config_path):
        os.makedirs(config_path)

    try:
        with open(os.path.join(config_path, "config.json")) as config_file:
            global config
            config = json.load(config_file)
    except FileNotFoundError:
        open(os.path.join(config_path, "config.json"), "w")
        typer.run(setup)
    except json.JSONDecodeError:
        center_print(
            "Something's wrong with your config file. You can fix ~/.config/please/config.json file manually or you can enter your name again in the setup wizard to reset the config file. ENTERING NAME WILL OVERWRITE YOUR PREVIOUS CONFIG.", COLOR_WARNING)
        typer.run(setup)
    else:
        if config["initial_setup_done"] is True:
            app()
        else:
            typer.run(setup)


main()
