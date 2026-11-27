from task_manager import (
    load_tasks, add_task, view_tasks, complete_task,
    edit_task, delete_task, search_tasks, show_stats
)

def main():
    print("=" * 50)
    print("          📝 SWYNEX TASK MANAGER")
    print("        Advanced CLI Application")
    print("=" * 50)

    tasks = load_tasks()

    while True:
        print("\n" + "─" * 40)
        print("1.  Add New Task")
        print("2.  View All Tasks")
        print("3.  View Pending Tasks")
        print("4.  View Completed Tasks")
        print("5.  Mark as Completed")
        print("6.  Edit Task")
        print("7.  Delete Task")
        print("8.  Search Tasks")
        print("9.  Task Statistics")
        print("10. Exit")
        print("─" * 40)

        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            tasks = add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, "Pending")
        elif choice == "4":
            view_tasks(tasks, "Completed")
        elif choice == "5":
            tasks = complete_task(tasks)
        elif choice == "6":
            tasks = edit_task(tasks)
        elif choice == "7":
            tasks = delete_task(tasks)
        elif choice == "8":
            search_tasks(tasks)
        elif choice == "9":
            show_stats(tasks)
        elif choice == "10":
            print("\n👋 Thank you for using SWYNEX Task Manager!")
            print("Internship Task Completed Successfully 🚀")
            break
        else:
            print("❌ Invalid choice! Please enter 1 to 10.")

if __name__ == "__main__":
    main()