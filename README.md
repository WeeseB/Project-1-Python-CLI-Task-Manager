# Task Scheduler CLI

A simple **command-line task scheduler written in Python** that allows you to create, modify, delete, filter, and complete tasks. Tasks are stored locally in a `tasks.json` file, making the tool lightweight and portable.

The program uses Python's `argparse` module to provide a clean CLI interface and stores tasks as dictionaries inside a JSON list. 

---

# Features

* Create tasks with **name, importance, and due date**
* List all tasks with their IDs
* Modify task fields (name, importance, date)
* Mark tasks as **complete**
* Delete tasks by ID
* Filter tasks by different attributes
* Clear all tasks
* Automatic creation of `tasks.json` if it does not exist

---

# Task Structure

Each task is stored in JSON with the following format:

```json
{
  "id": 0,
  "name": "Finish assignment",
  "importance": "high",
  "date": "2026/03/15",
  "state": "Incomplete"
}
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/task-scheduler-cli.git
cd task-scheduler-cli
```

Ensure Python 3 is installed:

```bash
python --version
```

Run the script:

```bash
python main.py
```

The program automatically creates `tasks.json` if it does not exist.

---

# Usage

## List All Tasks

```bash
python main.py --list
```

Example output:

```
{'id': 0,
 'name': 'Finish assignment',
 'importance': 'high',
 'date': '2026/03/15',
 'state': 'Incomplete'}
```

---

# Create a Task

```bash
python main.py --create "Finish_project" high 2026/03/15
```

Arguments:

```
name importance date
```

Where:

* importance = `low | medium | high`
* date format = `YYYY/MM/DD`

Example:

```bash
python main.py --create "Buy_groceries" medium 2026/03/20
```

---

# Delete a Task

Delete a task using its ID:

```bash
python main.py --delete 0
```

Tip: run `--list` first to see task IDs.

---

# Mark Task as Complete

```bash
python main.py --complete 0
```

The task state will change to:

```
"state": "Complete"
```

---

# Modify a Task

You can modify one or multiple fields.

Syntax:

```bash
python main.py --modify ID field=value field=value
```

Example:

```bash
python main.py --modify 0 name=Study importance=high date=2026/04/01
```

Modify only one field:

```bash
python main.py --modify 0 importance=low
```

Available fields:

```
name
importance
date
```

---

# Filter Tasks

You can filter tasks by attributes.

Syntax:

```bash
python main.py --filter key=value key=value
```

Examples:

Filter by importance:

```bash
python main.py --filter importance=high
```

Filter by name:

```bash
python main.py --filter name=Study
```

Filter by state:

```bash
python main.py --filter state=Complete
```

Filter by multiple attributes:

```bash
python main.py --filter importance=high state=Incomplete
```

---

# Clear All Tasks

Remove all tasks from the scheduler:

```bash
python main.py --clearall
```

This will empty the `tasks.json` file.

---

# Example Workflow

Create tasks:

```bash
python main.py --create "Study" high 2026/03/15
python main.py --create "Gym" medium 2026/03/16
```

List tasks:

```bash
python main.py --list
```

Complete a task:

```bash
python main.py --complete 0
```

Filter tasks:

```bash
python main.py --filter state=Incomplete
```

Delete a task:

```bash
python main.py --delete 1
```

---

# Git Workflow (Commit & Push)

Initialize Git:

```bash
git init
```

Add files:

```bash
git add .
```

Create a commit:

```bash
git commit -m "Initial commit - task scheduler CLI"
```

Create a GitHub repository, then link it:

```bash
git remote add origin https://github.com/yourusername/task-scheduler-cli.git
```

Push to GitHub:

```bash
git branch -M main
git push -u origin main
```

---

# Project Structure

```
task-scheduler-cli/
│
├── main.py
├── tasks.json
└── README.md
```

---

# Future Improvements

Possible improvements:

* Add sorting by date or importance
* Add colored CLI output
* Add task reminders
* Support time (`HH:MM`)
* Export tasks to CSV or Markdown
* Unit tests

---

# License

MIT License
