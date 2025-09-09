"""
Create a simple command-line application that manages a list of tasks. 
Each task has a title, description, and a status (incomplete or complete).

- List actions: 
+ add a task
+ remove a task
+ mark a task as complete/incomplete (toggle status)
+ view all tasks (regardless of status)
- Task: title (unique), description, status (incomplete/complete)
- Keep the tasks when it's complete
- Duplicate title => warning 
- Remove a task that doesn't exist => error message

Class Task:
- Input: title (string and unique), description (string), status (string: incomplete/complete)
- Function: Update the status of the task (toggle between incomplete and complete):
+ no input 
+ Output: updated status (message)

Class TaskManager:
- Attributes: Dictionary of tasks => Should use dictionary {title: Task()}
- Functions:
    - Display all tasks (regardless of status)
        + No input 
        + If no task => Print a message to the user (no task available)
        + Output: A list of tasks with their title, description, and status
    - Add a task:
        + Input: Title(string), Description(string) - status is default to incomplete
        + Check if title is already in the list of tasks:
            + Duplicate => warning and do nothing
            + Not duplicate => add the task to the list
        + Output: a message to user (adding task successfully including the task information)
    - Remove a task:
        + Input: Title(string)
        + Check if title is in the list of tasks:
            + Not exist => error message and do nothing
            + Exist => remove the task from the list
        + Output: a message to user (removing task successfully including the task information) 
    - Mark a task as complete/incomplete (toggle status):
        + Input: Title(string)
        + Check if title is in the list of tasks:
            + Not exist => error message and do nothing
            + Exist => update the status of the task (toggle between incomplete and complete) 
                    => call the update status function in Task class
        + Output: a message with the task information
"""

class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = "incomplete"  # default
    def update_status(self):
        if self.status == "incomplete":
            self.status = "complete"
        else:
            self.status = "incomplete"
        return (f"Task '{self.title}' status has been updated to {self.status}.")
    
class TaskManager:
    def __init__(self):
        self.tasks = {}
    def display(self):
        if not self.tasks:
            print("The task list is empty.")
        for task in self.tasks:
            print (f"Title: {task}, Description: {self.tasks[task].description}, Status: {self.tasks[task].status}")
    def add_task(self, title, description):
        if not title:
            return "Task title cannot be empty."
        if title in self.tasks:
            return "This task title already exists. Please use a different title."
        new_task = Task(title, description)
        self.tasks[title] = new_task
        return (f"Task '{title}' has been added successfully with description '{description}' and status '{new_task.status}'.")
    def remove_task(self, title):
        if not title:
            return "Task title cannot be empty."
        if title not in self.tasks:
            return "Error: This task does not exist."
        del self.tasks[title]
        return (f"Task '{title}' has been removed successfully.")
    def update_task_status(self, title):
        if not title:
            return "Task title cannot be empty."
        if title not in self.tasks:
            return "Error: This task does not exist."
        return self.tasks[title].update_status()
    

# Testing
task_manager = TaskManager()

print(task_manager.display())  
# Expect an empty message 

print(task_manager.add_task("Task1", "Description1"))
print(task_manager.add_task("Task2", "Description2"))
print(task_manager.update_task_status("Task2"))
print(task_manager.display())
# Expect a list of 2 tasks (Task1 and Task2 (complete))

print(task_manager.add_task("Task1", "Description3"))
# Expect a duplicate warning message

print(task_manager.add_task("", "Description None"))
# Expect an error message (empty title)

print(task_manager.remove_task("Task2"))
# Expect a successful removing message
print(task_manager.display())
# Expect a list of 1 task (Task1)

print(task_manager.remove_task("Task3"))
# Expect an error message (Task3 does not exist)

print(task_manager.remove_task(""))
# Expect an error message (empty title)





    
    