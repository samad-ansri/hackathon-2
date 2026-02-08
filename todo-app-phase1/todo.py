from models import Task

class TodoApp:
    def __init__(self):
        self.tasks = []
        self.counter = 1

    def add_task(self, title, description):
        task = Task(self.counter, title, description)
        self.tasks.append(task)
        self.counter += 1
        print("Task added successfully.")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            status = "✓" if task.completed else "✗"
            print(f"[{status}] {task.id}. {task.title} - {task.description}")

    def update_task(self, task_id, title, description):
        for task in self.tasks:
            if task.id == task_id:
                task.title = title
                task.description = description
                print("Task updated.")
                return
        print("Task not found.")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print("Task deleted.")
                return
        print("Task not found.")

    def toggle_complete(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = not task.completed
                print("Task status updated.")
                return
        print("Task not found.")
