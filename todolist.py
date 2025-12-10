import os

TASKS_FILE = "tasks.txt"

def load_tasks():
    """Loads tasks from the text file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return [line.strip() for line in file.readlines()]

def save_tasks(tasks):
    """Saves the current list to the text file."""
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks(tasks):
    """Displays the list to the user."""
    print("\n--- YOUR TO-DO LIST ---")
    if not tasks:
        print("Your list is empty!")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def main():
    tasks = load_tasks()
    
    while True:
        print("\n1. View Tasks | 2. Add Task | 3. Delete Task | 4. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            print("Task added!")
        elif choice == '3':
            show_tasks(tasks)
            try:
                task_num = int(input("Enter task number to delete: "))
                removed = tasks.pop(task_num - 1)
                print(f"Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid number. Please try again.")
        elif choice == '4':
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()