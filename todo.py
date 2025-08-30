import json
import os

# -------- Task Class --------
class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def mark_completed(self):
        self.completed = True


# -------- File Handling --------
def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump([task.__dict__ for task in tasks], f, indent=4)


def load_tasks(filename="tasks.json"):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as f:
        data = json.load(f)
        return [Task(**task) for task in data]


# -------- Display Tasks --------
def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks available!\n")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "Completed" if task.completed else "Pending"
        print(f"{i}. {task.title} [{task.category}] - {task.description} ({status})")
    print()


# -------- Main CLI --------
def main():
    tasks = load_tasks()

    while True:
        print("\n===== Personal To-Do List =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            category = input("Enter task category (Work/Personal/Urgent): ")
            tasks.append(Task(title, description, category))
            print("Task added successfully!")

        elif choice == '2':
            display_tasks(tasks)

        elif choice == '3':
            display_tasks(tasks)
            if tasks:
                try:
                    idx = int(input("Enter task number to mark as completed: ")) - 1
                    if 0 <= idx < len(tasks):
                        tasks[idx].mark_completed()
                        print("Task marked as completed!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == '4':
            display_tasks(tasks)
            if tasks:
                try:
                    idx = int(input("Enter task number to delete: ")) - 1
                    if 0 <= idx < len(tasks):
                        deleted = tasks.pop(idx)
                        print(f"Task '{deleted.title}' deleted!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == '5':
            save_tasks(tasks)
            print("Tasks saved. Exiting...")
            break

        else:
            print("Invalid option, try again!")


if __name__ == "__main__":
    main()