# Task Scheduler CLI

A lightweight **command-line task manager written in Python** that stores tasks in a JSON file and allows you to create, modify, filter, complete, and delete tasks directly from the terminal.

This tool is designed as a simple but robust exercise in **command-line interface design, argument parsing, and persistent storage using JSON**. It demonstrates how to combine `argparse`, file I/O, and Python data structures to build a functional CLI application.

---

## Features

The task scheduler supports the following operations:

### Create tasks

Add a new task with a name, importance level, and due date.

Example:

```
--create "Homework" high 2026/03/11
```

Each task is assigned a **unique immutable ID** so that it can be referenced reliably even if other tasks are deleted.

---

### List tasks

Display all tasks currently stored in the scheduler.

Example:

```
--list
```

---

### Delete tasks

Remove a task using its unique ID.

Example:

```
--delete 4
```

The program searches the task list for the matching ID and removes the corresponding entry.

---

### Modify tasks

Update one or more fields of an existing task.

Example:

```
--modify 4 name=Homework importance=high date=2026/03/15
```

You can modify any combination of fields.

---

### Mark tasks as complete

Mark a task as completed.

Example:

```
--complete 4
```

The task’s state is updated in the JSON storage.

---

### Filter tasks

Filter tasks based on specific criteria.

Example:

```
--filter importance=high
```

Multiple filters can be combined:

```
--filter name=Homework importance=high
```

Only tasks matching **all conditions** will be returned.

---

### Clear all tasks

Remove every task from the scheduler.

Example:

```
--clearall
```

This resets the task file to an empty list.

---

## Task Storage

Tasks are stored in a JSON file (`tasks.json`).
Each task is represented as a dictionary with fields such as:

```json
{
    "id": 4,
    "name": "Homework",
    "importance": "high",
    "date": "2026/03/11",
    "State": "Complete"
}
```

The program loads this file into Python, modifies the in-memory data structure, and writes the updated list back to disk.

---

## Technologies Used

* **Python 3**
* `argparse` for CLI argument parsing
* `json` for persistent storage
* `datetime` for date handling
* Standard Python data structures (lists and dictionaries)

---

## Design Principles

This project focuses on:

* Building a **modular CLI application**
* Maintaining **stable unique identifiers for tasks**
* Using **JSON as lightweight persistent storage**
* Implementing robust **argument parsing and validation**
* Practicing **Python file handling and data manipulation**

---

## Example Workflow

Create a task:

```
python scheduler.py --create "Homework" high 2026/03/11
```

List tasks:

```
python scheduler.py --list
```

Complete a task:

```
python scheduler.py --complete 4
```

Delete a task:

```
python scheduler.py --delete 4
```

---

## Purpose of the Project

This project was developed as a practical exercise to improve:

* Python scripting skills
* CLI tool development
* Working with structured data formats
* Designing maintainable command-line workflows

---

## Future Improvements

Potential enhancements include:

* Better formatted task output (tables)
* Task sorting by priority or date
* Interactive mode
* Colored terminal output
* Export/import functionality
* Automatic overdue detection

---

## License

This project is intended for educational use and experimentation.
