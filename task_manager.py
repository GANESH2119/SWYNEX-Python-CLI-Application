import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except Exception:
        print("⚠️ Error loading tasks. Starting fresh.")
        return []

def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(tasks, f, indent=4)
    except Exception as e:
        print(f"❌ Error saving: {e}")

def generate_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(tasks):
    print("\n➕ Add New Task")
    title = input("Title: ").strip()
    if not title:
        print("❌ Title cannot be empty!")
        return tasks

    description = input("Description (optional): ").strip()

    while True:
        priority = input("Priority (High / Medium / Low): ").strip().capitalize()
        if priority in ["High", "Medium", "Low"]:
            break
        print("❌ Enter only High, Medium or Low")

    due_date = input("Due Date (YYYY-MM-DD) or leave empty: ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("❌ Invalid date format! Task added without due date.")
            due_date = ""

    task = {
        "id": generate_id(tasks),
        "title": title,
        "description": description,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"\n✅ Task '{title}' added successfully!")
    return tasks

def display_task(task):
    status_icon = "✅" if task["status"] == "Completed" else "⏳"
    priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(task["priority"], "")

    print(f"\n{status_icon} [{task['id']}] {task['title']}")
    print(f"   Priority : {priority_icon} {task['priority']}")
    if task["description"]:
        print(f"   Desc     : {task['description']}")
    if task["due_date"]:
        print(f"   Due Date : {task['due_date']}")
    print(f"   Status   : {task['status']}")
    print(f"   Created  : {task['created_at']}")
    print("-" * 45)

def view_tasks(tasks, filter_status=None):
    filtered = tasks
    if filter_status:
        filtered = [t for t in tasks if t["status"] == filter_status]

    if not filtered:
        print("\n📭 No tasks found.")
        return

    print(f"\n📋 {'All' if not filter_status else filter_status} Tasks ({len(filtered)})")
    print("=" * 45)
    for task in filtered:
        display_task(task)

def complete_task(tasks):
    view_tasks(tasks, "Pending")
    if not any(t["status"] == "Pending" for t in tasks):
        return tasks

    try:
        task_id = int(input("\nEnter Task ID to mark as Completed: "))
        for task in tasks:
            if task["id"] == task_id and task["status"] == "Pending":
                task["status"] = "Completed"
                save_tasks(tasks)
                print("✅ Task marked as Completed!")
                return tasks
        print("❌ Task not found or already completed!")
    except ValueError:
        print("❌ Please enter a valid number!")
    return tasks

def edit_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return tasks

    try:
        task_id = int(input("\nEnter Task ID to Edit: "))
        task = next((t for t in tasks if t["id"] == task_id), None)

        if not task:
            print("❌ Task not found!")
            return tasks

        print("\nLeave empty if you don't want to change")

        new_title = input(f"New Title ({task['title']}): ").strip()
        if new_title:
            task["title"] = new_title

        new_desc = input(f"New Description ({task['description']}): ").strip()
        if new_desc:
            task["description"] = new_desc

        new_priority = input(f"New Priority ({task['priority']}): ").strip().capitalize()
        if new_priority in ["High", "Medium", "Low"]:
            task["priority"] = new_priority

        new_due = input(f"New Due Date ({task['due_date']}): ").strip()
        if new_due:
            try:
                datetime.strptime(new_due, "%Y-%m-%d")
                task["due_date"] = new_due
            except ValueError:
                print("❌ Invalid date. Due date not changed.")

        save_tasks(tasks)
        print("✅ Task updated successfully!")
    except ValueError:
        print("❌ Please enter a valid number!")
    return tasks

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return tasks

    try:
        task_id = int(input("\nEnter Task ID to Delete: "))
        new_tasks = [t for t in tasks if t["id"] != task_id]

        if len(new_tasks) == len(tasks):
            print("❌ Task ID not found!")
            return tasks

        save_tasks(new_tasks)
        print("🗑️ Task deleted successfully!")
        return new_tasks
    except ValueError:
        print("❌ Please enter a valid number!")
    return tasks

def search_tasks(tasks):
    keyword = input("\nEnter keyword to search: ").strip().lower()
    if not keyword:
        print("❌ Keyword cannot be empty!")
        return

    results = [t for t in tasks if keyword in t["title"].lower() or keyword in t["description"].lower()]

    if not results:
        print("🔍 No matching tasks found.")
        return

    print(f"\n🔍 Search Results ({len(results)})")
    print("=" * 45)
    for task in results:
        display_task(task)

def show_stats(tasks):
    total = len(tasks)
    completed = len([t for t in tasks if t["status"] == "Completed"])
    pending = total - completed
    high = len([t for t in tasks if t["priority"] == "High" and t["status"] == "Pending"])

    print("\n📊 Task Statistics")
    print("=" * 30)
    print(f"Total Tasks     : {total}")
    print(f"Pending         : {pending}")
    print(f"Completed       : {completed}")
    print(f"High Priority   : {high}")
    print("=" * 30)