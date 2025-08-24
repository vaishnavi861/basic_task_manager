# src/main.py
from .manager import TaskManager

def menu():
    manager = TaskManager()

    while True:
        print("\n===== Your Task Manager =====")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. List Tasks")
        print("4. Recommend Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            desc = input("Enter task description: ")
            try:
                pr = int(input("Priority (1=High, 2=Medium, 3=Low): "))
                if pr not in [1, 2, 3]:
                    raise ValueError
            except ValueError:
                print("⚠️ Invalid priority. Defaulting to Medium.")
                pr = 2
            manager.add_task(desc, pr)

        elif choice == "2":
            tid = input("Enter Task ID to remove: ")
            manager.remove_task(tid)

        elif choice == "3":
            manager.list_tasks()

        elif choice == "4":
            kw = input("Enter keyword for recommendation: ")
            manager.recommend_task(kw)

        elif choice == "5":
            print("👋 Exiting Task Manager.")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
