import uuid
from .task import Task
from . import utils

class TaskManager:
    def __init__(self):
        self.tasks=[]
        self.load_tasks()
    
    def load_tasks(self):
        data=utils.load_csv()
        for row in data:
            self.tasks.append(Task(row["id"],row["description"],row["priority"]))

    def save_tasks(self):
        utils.save_csv(self.tasks)

    def add_task(self,description,priority=2):
        task_id=str(uuid.uuid4())[:8]
        task = Task(task_id,description,priority)
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task added: {task} ")
    
    def remove_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print(f"🗑️ Task removed: {task}")
                return
        print("⚠️ Task ID not found.")

    def list_tasks(self):
        if not self.tasks:
            print("📭 No tasks available.")
            return
        print("\n📌 Task List:")
        for task in sorted(self.tasks, key=lambda x: x.priority):
            print(task)

    def recommend_task(self, keyword):
        recommendations = [t for t in self.tasks if keyword.lower() in t.description.lower()]
        if recommendations:
            print(f"\n🤖 Recommended tasks for '{keyword}':")
            for t in recommendations:
                print(t)
        else:
            print(f"❌ No tasks found matching '{keyword}'.")