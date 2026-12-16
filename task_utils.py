from datetime import datetime
import validation

tasks = []

def add_task(title, description, due_date):
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")

def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")

def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["completed"]]
    if len(pending) == 0:
        print("No pending tasks.")
    else:
        for i, t in enumerate(tasks):
            if not t["completed"]:
                print(f"[{i}] {t['title']} - {t['description']} (Due: {t['due_date']})")

def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0.0
    completed_count = sum(1 for t in tasks if t["completed"])
    progress = (completed_count / len(tasks)) * 100
    return progress