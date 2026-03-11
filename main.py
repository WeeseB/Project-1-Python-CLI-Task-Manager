import json
from datetime import datetime
import argparse



parser = argparse.ArgumentParser(description = "Task scheduler. Please enter the code to: create, delete, modify, filter, or complete a task")

parser.add_argument('-l', '--list', action='store_true', help ='Lists all the available tasks with their indexes')
parser.add_argument('-c', '--create', nargs = 3, type=str, help='Enter your task name, importance and date in this form (name [low, medium, high] yyyy/mm/dd)')
parser.add_argument('-d', '--delete', nargs = 1, type=int, help="Enter the index of the task you want to delete (use --list to see all indexes)" )
parser.add_argument('-m', '--modify', nargs = '+', type=str, help='Modify a task in this format [index name=xxxxx importance=xxxxx date=xxxxx]. You can choose to only modify one value')
parser.add_argument('-com', '--complete', nargs = 1, type=int, help='Completes a task and marks it as COMPLETE')
parser.add_argument('-f', '--filter', nargs = '+', type=str, help='Filters by your choice, type like: [index=xxxxxx name=xxxxxx importance=xxxxxx year=xxxxxx month=xxxxxx day=xxxxxx time=xxxxxx]')
parser.add_argument('-cl', '--clearall', action='store_true', help='Clears all tasks.')

args=parser.parse_args()

# If --list was written:

if args.list:
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    if len(tasks) == 0:
        print("No tasks to list.")
    else:
        for task in tasks:
            print(task)
    
# If --create was written:

elif args.create:

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
        list_of_ids = []
    
    if tasks:
        max_id = max(task['id'] for task in tasks)
        new_id = max_id + 1
    else: new_id = 0

    new_dictionary = dict(id = new_id, name = args.create[0], importance = args.create[1], date = args.create[2])
    tasks.append(new_dictionary)
    
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent = 4)

# If --delete was written:

elif args.delete:
    target_id = args.delete[0]

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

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
    if len(tasks) == 0:
        print("No tasks to complete.")
    elif len(tasks) > 0:
        for task in tasks:
            if task['id'] == target_id:
                task["State"] = "Complete"
                break
    
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent = 4)

#if --modify was written:

elif args.modify:
    target_id = int(args.modify[0])

    with open('tasks.json', 'r') as file:
        tasks = json.load(file)

    for task in tasks:
        if task['id'] == target_id:

            for arg in args.modify[1:]:

                if "name=" in arg:
                    task["name"] = arg[5:]

                elif "importance=" in arg:
                    task["importance"] = arg[11:]

                elif "date=" in arg:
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

    for arg in args.filter:

        if "name=" in arg:
            name_filter = arg[5:]

        elif "importance=" in arg:
            importance_filter = arg[11:]

        elif "date=" in arg:
            date_filter = arg[5:]

    filtered_tasks = []

    for task in tasks:

        if name_filter and task["name"] != name_filter:
            continue

        if importance_filter and task["importance"] != importance_filter:
            continue

        if date_filter and task["date"] != date_filter:
            continue

        filtered_tasks.append(task)

    print(filtered_tasks)

# If --clearall was written:

elif args.clearall:
    with open('tasks.json', 'r') as file:
        tasks = json.load(file)
    tasks.clear()
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file, indent=4)