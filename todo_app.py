import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    # Load existing tasks from JSON file if it exists
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, IOError):
        print("[Warning] Could not read tasks.json properly. Starting with an empty list.")
        return []


def save_tasks(tasks):
    # Save the list of task dictionaries to the file
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
        return True
    except IOError as e:
        print(f"[Error] Failed to save tasks: {e}")
        return False


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(tasks):
    print("\n--- Add New Task ---")
    title = input("Enter task description: ").strip()
    if not title:
        print("Task description cannot be empty!")
        return

    print("Select Priority: [1] High   [2] Medium   [3] Low (default: Medium)")
    p_choice = input("Priority choice (1-3): ").strip()
    priority_map = {"1": "High", "2": "Medium", "3": "Low"}
    priority = priority_map.get(p_choice, "Medium")

    category = input("Category (e.g., Study, Project, Personal) [Press Enter for General]: ").strip()
    if not category:
        category = "General"

    new_task = {
        "id": get_next_id(tasks),
        "title": title,
        "category": category,
        "priority": priority,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{title}' added successfully (ID: {new_task['id']}).")


def display_tasks(tasks, filter_status=None):
    if not tasks:
        print("\nYour to-do list is currently empty.")
        return

    filtered = tasks
    if filter_status:
        filtered = [t for t in tasks if t["status"].lower() == filter_status.lower()]
        if not filtered:
            print(f"\nNo tasks found with status: {filter_status}")
            return

    print("\n" + "=" * 94)
    print(f"{'ID':<5} | {'Status':<11} | {'Priority':<8} | {'Category':<12} | {'Task Description':<36} | {'Created'}")
    print("-" * 94)

    for task in filtered:
        status_label = "[Done]" if task["status"] == "Completed" else "[Pending]"
        title_display = task["title"] if len(task["title"]) <= 36 else task["title"][:33] + "..."
        cat_display = task.get("category", "General")[:12]
        created = task.get("created_at", "N/A")

        print(f"{task['id']:<5} | {status_label:<11} | {task['priority']:<8} | {cat_display:<12} | {title_display:<36} | {created}")

    print("=" * 94)

    # Quick summary statistics
    total = len(tasks)
    completed = sum(1 for t in tasks if t["status"] == "Completed")
    pending = total - completed
    progress = (completed / total) * 100 if total > 0 else 0.0
    print(f"Summary: Total: {total} | Completed: {completed} | Pending: {pending} | Progress: {progress:.1f}%")


def mark_task_completed(tasks):
    if not tasks:
        print("\nNo tasks available to update.")
        return

    display_tasks(tasks)
    try:
        task_id = int(input("\nEnter the Task ID to mark as completed: ").strip())
    except ValueError:
        print("Invalid input! Please enter a numeric Task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Completed":
                print(f"Task ID {task_id} is already marked as completed.")
            else:
                task["status"] = "Completed"
                save_tasks(tasks)
                print(f"Task '{task['title']}' marked as Completed!")
            return

    print(f"Task with ID {task_id} was not found.")


def edit_task(tasks):
    # Allows updating task title or priority (Complete CRUD - Update operation)
    if not tasks:
        print("\nNo tasks available to edit.")
        return

    display_tasks(tasks)
    try:
        task_id = int(input("\nEnter the Task ID you want to edit: ").strip())
    except ValueError:
        print("Invalid input! Please enter a numeric Task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:
            print(f"\nEditing Task: {task['title']} (Press Enter to keep current value)")
            new_title = input(f"New description [{task['title']}]: ").strip()
            if new_title:
                task["title"] = new_title

            print("New Priority: [1] High  [2] Medium  [3] Low")
            p_choice = input(f"Priority choice (Current: {task['priority']}): ").strip()
            priority_map = {"1": "High", "2": "Medium", "3": "Low"}
            if p_choice in priority_map:
                task["priority"] = priority_map[p_choice]

            new_cat = input(f"New category [{task.get('category', 'General')}]: ").strip()
            if new_cat:
                task["category"] = new_cat

            save_tasks(tasks)
            print("Task updated successfully.")
            return

    print(f"Task with ID {task_id} was not found.")


def delete_task(tasks):
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    display_tasks(tasks)
    try:
        task_id = int(input("\nEnter the Task ID to delete: ").strip())
    except ValueError:
        print("Invalid input! Please enter a numeric Task ID.")
        return

    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"Are you sure you want to delete '{task['title']}'? (y/n): ").strip().lower()
            if confirm == "y":
                removed = tasks.pop(index)
                save_tasks(tasks)
                print(f"Task '{removed['title']}' deleted from the list.")
            else:
                print("Deletion cancelled.")
            return

    print(f"Task with ID {task_id} was not found.")


def main():
    tasks = load_tasks()

    while True:
        print("\n========================================")
        print("       DAILY TO-DO LIST MANAGER         ")
        print("========================================")
        print("1. Add a New Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks Only")
        print("4. Mark Task as Completed")
        print("5. Edit / Update a Task")
        print("6. Delete a Task")
        print("7. Save & Exit")
        print("----------------------------------------")

        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            display_tasks(tasks)
        elif choice == "3":
            display_tasks(tasks, filter_status="Pending")
        elif choice == "4":
            mark_task_completed(tasks)
        elif choice == "5":
            edit_task(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "7":
            if save_tasks(tasks):
                print("All tasks saved to tasks.json. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
