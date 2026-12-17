import os
import sys

# Explicitly add the student folder so CodeGrade can find task_utils.py and validation.py
sys.path.insert(0, "/home/codegrade/student")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import task_utils
import validation


def main():
    while True:
        print("\nTask Manager")
        print("1. Add task")
        print("2. Mark task as complete")
        print("3. View pending tasks")
        print("4. Track progress")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            is_valid, error = validation.validate_task_title(title)
            if not is_valid:
                print(f"Error: {error}")
                continue

            description = input("Enter task description: ")
            is_valid, error = validation.validate_task_description(description)
            if not is_valid:
                print(f"Error: {error}")
                continue

            due_date = input("Enter due date (YYYY-MM-DD): ")
            is_valid, error = validation.validate_due_date(due_date)
            if not is_valid:
                print(f"Error: {error}")
                continue

            task_utils.add_task(title, description, due_date)

        elif choice == "2":
            task_id = input("Enter task number to mark complete: ").strip()
            task_utils.mark_task_complete(task_id)

        elif choice == "3":
            task_utils.view_pending_tasks()

        elif choice == "4":
            task_utils.track_progress()

        elif choice == "5":
            print("Exiting Task Manager.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()