# Python To-Do List (JSON Storage)

## Project Description
A command-line to-do list application developed using Python. It allows users to add, display, and complete tasks. Tasks are stored in a JSON file and remain available between program runs.

## Features
- Add new tasks.
- Display all tasks with numbering.
- Mark tasks as completed.
- Save and load tasks using JSON.
- Validate blank titles and invalid task numbers.
- Handle a missing JSON file without crashing.

## Technologies Used
- Python
- JSON
- pathlib
- sys

## How to Run

Open the project folder in PowerShell.

Display tasks:
`py -3 todo.py list`

Add a task:
`py -3 todo.py add Learn Python`

Complete a task:
`py -3 todo.py done 1`

## Files
- todo.py – Main application.
- tasks.json – Task storage.
- session.txt – Test session evidence.

## Testing
Tested the add, list and done commands, invalid inputs, and missing JSON file handling.

## What I Learned
I learned JSON file handling, Python functions, command-line arguments, exception handling, and file operations.
