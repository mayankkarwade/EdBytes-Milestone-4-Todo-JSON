
"""EdBytes practice pack: a to-do list saved in JSON."""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def print_usage():
    print("Commands:")
    print("  list            show every task")
    print("  add <title>     add a new task")
    print("  done <number>   mark a task as finished")


def load_tasks():
    """Load tasks from JSON file."""

    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def main(args):
    tasks = load_tasks()

    if not args:
        print_usage()
        return

    command = args[0].lower()

    if command == "list":

        if not tasks:
            print("No tasks found.")
            return

        for number, task in enumerate(tasks, start=1):
            status = "[x]" if task["done"] else "[ ]"
            print(f"{number}. {status} {task['title']}")

    elif command == "add":

        title = " ".join(args[1:]).strip()

        if not title:
            print("Error: Task title cannot be blank.")
            return

        tasks.append({
            "title": title,
            "done": False
        })

        save_tasks(tasks)

        print(f"Task added: {title}")

    elif command == "done":

        if len(args) < 2:
            print("Error: Please provide a task number.")
            return

        try:
            number = int(args[1])
        except ValueError:
            print("Error: Task number must be numeric.")
            return

        if number < 1 or number > len(tasks):
            print("Error: Task number is outside the list.")
            return

        tasks[number - 1]["done"] = True

        save_tasks(tasks)

        print(f"Task completed: {tasks[number - 1]['title']}")

    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main(sys.argv[1:])
