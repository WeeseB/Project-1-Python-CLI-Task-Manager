import json
from datetime import datetime
import argparse
from pathlib import Path
import pprint
import sys

parser = argparse.ArgumentParser(description = "Task scheduler. Please enter the code to: create, delete, modify, filter, or complete a task")

parser.add_argument('-l', '--list', action='store_true', help ='Syntax: python main.py --list -> Lists all available tasks')
parser.add_argument('-c', '--create', nargs = 3, type=str, help='Syntax: python main.py --create task_name task_importance task_date -> importance=low/medium/high and date=yyyy/mm/dd')
parser.add_argument('-d', '--delete', nargs = 1, type=int, help="Syntax: python main.py --delete task_name task_id -> Deletes the task with the given id" )
parser.add_argument('-m', '--modify', nargs = '+', type=str, help='Syntax: python main.py --modify task_id parameter=change -> Changes the parameter to the "change" input value')
parser.add_argument('-com', '--complete', nargs = 1, type=int, help='Syntax: python main.py --complete task_id -> Marks the task with the given id as "Complete"')
parser.add_argument('-f', '--filter', nargs = '+', type=str, help='Syntax: python main.py --filter filter1=value1 filter2=value2 filter3=value3 -> Can use one or more filters: name, importance, date, state')
parser.add_argument('-cl', '--clearall', action='store_true', help='Syntax: python main.py --clearall -> Clears all tasks.')

args=parser.parse_args()

file_path = Path("tasks.json")
if not file_path.exists():
    with open(file_path, "w") as file:
        json.dump([], file, indent=4)


def validate_date(text):
    try:
        return datetime.strptime(text, "%Y/%m/%d")
    except ValueError:
        print("Invalid date format. Use YYYY/MM/DD.")
        sys.exit(1)
    
def validate_importance(text):
    valid = ['low','medium', 'high']
    if text.lower() not in valid:
        print("Invalid importance format. Use: low, medium, or high")
        sys.exit(1)
    return text.lower()

# If --list was written:

if args.list:
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    if len(tasks) == 0:
        print("No tasks to list.")
    else:
        for task in tasks:
            pprint.pprint(task)
    
# If --create was written:

elif args.create:
    validate_date(args.create[2])
    validate_importance(args.create[1])
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    
    if tasks:
        max_id = max(task['id'] for task in tasks)
        new_id = max_id + 1
    else: new_id = 0

    new_dictionary = dict(id = new_id, name = args.create[0], importance = args.create[1], date = args.create[2], state = 'Incomplete')
    tasks.append(new_dictionary)
    
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent = 4)

# If --delete was written:

elif args.delete:
    target_id = args.delete[0]

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    
    flag_found = False
    for task in tasks:
        if target_id in task.values():
            flag_found = True
            break
    if not flag_found:
        print("Invalid id argument: id doesn't exist.")
        sys.exit(1)

    for i, task in enumerate(tasks):
        if task['id'] == target_id:
            del tasks[i]
            break

    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent = 4)

    print("Task deleted successfully!")

# If --complete was written:

elif args.complete:

    target_id = args.complete[0]

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

    flag_found = False
    for task in tasks:
        if target_id in task.values():
            flag_found = True
            break
    if not flag_found:
        print("Invalid id argument: id doesn't exist.")
        sys.exit(1)

    for task in tasks:
        if task['id'] == target_id:
            task["state"] = "Complete"
            print("Task marked as 'Complete'.")
            break
    
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent = 4)

#if --modify was written:

elif args.modify:
    target_id = int(args.modify[0])

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

    flag_found = False
    for task in tasks:
        if target_id in task.values():
            flag_found = True
            break
    if not flag_found:
        print("Invalid id argument: id doesn't exist.")
        sys.exit(1)
        
    for task in tasks:
        if task['id'] == target_id:

            for arg in args.modify[1:]:

                if "name=" in arg:
                    task["name"] = arg[5:]

                elif "importance=" in arg:
                    validate_importance(arg[11:])
                    task["importance"] = arg[11:]

                elif "date=" in arg:
                    validate_date(arg[5:])
                    task["date"] = arg[5:]

            break

    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent=4)

# If --filter was written:

elif args.filter:

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

    name_filter = None
    importance_filter = None
    date_filter = None
    state_filter = None

    for arg in args.filter:

        if "name=" in arg:
            name_filter = arg[5:]

        elif "importance=" in arg:
            importance_filter = arg[11:]

        elif "date=" in arg:
            date_filter = arg[5:]
        
        elif "state=" in arg:
            state_filter = arg[6:]

    filtered_tasks = []

    for task in tasks:

        if name_filter and task["name"] != name_filter:
            continue

        if importance_filter and task["importance"] != importance_filter:
            continue

        if date_filter and task["date"] != date_filter:
            continue

        if state_filter and task["state"] != state_filter:
            continue

        filtered_tasks.append(task)

    if len(filtered_tasks) == 0:
        print("No tasks found using these filters!")
    else:
        pprint.pprint(filtered_tasks)

# If --clearall was written:

elif args.clearall:
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    tasks.clear()
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent=4)