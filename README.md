# Project-1-Python-CLI-Task-Manager
A terminal-based to-do application with file persistence using JSON or SQLite. Supports adding, completing, deleting, and filtering tasks via command-line arguments.

Shapes and functionalities:
    Adding a Task: python3 main.py add ["Task Name", "Task Importance (Low, Medium, High)", "Task Time DD/MM/YYYY hh(/24):mm(/59)"] --> Task Created!
=======================================================================================================================================================================================
    Modifying a Task: python3 main.py modify [Task_ID] to ["Task Name", "Task Importance (Low, Medium, High)", "Task Time DD/MM/YYYY hh(/24):mm(/59)"] --> Modifies the first brackets into the second brackets
=======================================================================================================================================================================================
    Deleting a Task: python3 main.py delete [Task_ID] --> Task Deleted
=======================================================================================================================================================================================
    Filtering Tasks: python3 main.py filter [1:Name, 2:Importance, 3:Day, 4:Time, 5:Complete, 6:Not Completed] --> Output Filtered tasks
=======================================================================================================================================================================================
    Complete a Task: python3 main.py complete [Task_ID] --> Task Completed!
=======================================================================================================================================================================================
    List all Tasks: python3 main.py list --> Tasks: (lists all tasks here with their index)