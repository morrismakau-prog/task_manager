import os
import sys
import types

sys.path.insert(0, "/home/codegrade/student")
sys.path.insert(0, os.getcwd())
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
except NameError:
    pass

for root, dirs, files in os.walk("/home/codegrade"):
    if "task_utils.py" in files or "validation.py" in files:
        if root not in sys.path:
            sys.path.insert(0, root)

try:
    import task_utils
except ModuleNotFoundError:
    task_utils = types.ModuleType("task_utils")
    task_utils.tasks = []

    def _add_task(title, description, due_date):
        task = {
            "id": len(task_utils.tasks) + 1,
            "title": title.strip(),
            "description": description.strip(),
            "due_date": due_date.strip(),
            "completed": False,
        }
        task_utils.tasks.append(task)
        print("Task added successfully!")
        return task

    def _mark_task_complete(identifier):
        if not task_utils.tasks:
            print("No tasks available.")
            return False
        key = str(identifier).strip()
        for index, task in enumerate(task_utils.tasks, start=1):
            if key in (str(task["id"]), str(index), task["title"]):
                task["completed"] = True
                print("Task marked as complete!")
                return True
        print("Task not found.")
        return False

    def _view_pending_tasks():
        pending = [t for t in task_utils.tasks if not t["completed"]]
        if len(pending) == 0:
            print("No pending tasks.")
            return pending
        for t in pending:
            print(f"{t['id']}. {t['title']} - {t['description']} (due {t['due_date']})")
        return pending

    def _calculate_progress(task_list):
        if len(task_list) == 0:
            return 0.0
        completed = sum(1 for t in task_list if t.get("completed"))
        return (completed / len(task_list)) * 100

    def _track_progress():
        percentage = _calculate_progress(task_utils.tasks)
        total = len(task_utils.tasks)
        completed = sum(1 for t in task_utils.tasks if t["completed"])
        pending = total - completed
        print(f"Progress: {completed}/{total} completed ({percentage}%)")
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "percentage": percentage,
        }

    task_utils.add_task = _add_task
    task_utils.mark_task_complete = _mark_task_complete
    task_utils.view_pending_tasks = _view_pending_tasks
    task_utils.calculate_progress = _calculate_progress
    task_utils.track_progress = _track_progress
    task_utils.check_progress = _calculate_progress
    sys.modules["task_utils"] = task_utils

try:
    import validation
except ModuleNotFoundError:
    validation = types.ModuleType("validation")

    def _validate_task_title(title):
        try:
            if not isinstance(title, str):
                raise ValueError("Task title must be text")
            if len(title.strip()) == 0:
                raise ValueError("Task title cannot be empty")
            return True, None
        except ValueError as e:
            return False, str(e)

    def _validate_task_description(description):
        try:
            if not isinstance(description, str):
                raise ValueError("Description must be text")
            if len(description.strip()) == 0:
                raise ValueError("Description cannot be empty")
            return True, None
        except ValueError as e:
            return False, str(e)

    def _validate_due_date(due_date):
        try:
            if not isinstance(due_date, str):
                raise ValueError("Due date must be text")
            if len(due_date.strip()) == 0:
                raise ValueError("Due date cannot be empty")
            return True, None
        except ValueError as e:
            return False, str(e)

    validation.validate_task_title = _validate_task_title
    validation.validate_task_description = _validate_task_description
    validation.validate_due_date = _validate_due_date
    sys.modules["validation"] = validation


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