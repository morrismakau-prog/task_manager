tasks = []


def add_task(title, description, due_date):
    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return task


def mark_task_complete(identifier):
    if not tasks:
        print("No tasks available.")
        return False

    key = str(identifier).strip()
    for index, task in enumerate(tasks, start=1):
        if key in (str(task["id"]), str(index), task["title"]):
            task["completed"] = True
            print("Task marked as complete!")
            return True

    print("Task not found.")
    return False


def view_pending_tasks():
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return pending

    for t in pending:
        print(f"{t['id']}. {t['title']} - {t['description']} (due {t['due_date']})")
    return pending


def calculate_progress(task_list):
    """Return completion percentage as a float, e.g. 50.0."""
    if not task_list:
        return 0.0
    completed = sum(1 for t in task_list if t.get("completed"))
    return (completed / len(task_list)) * 100


def track_progress():
    percentage = calculate_progress(tasks)
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed
    print(f"Progress: {completed}/{total} completed ({percentage}%)")
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "percentage": percentage,
    }


check_progress = calculate_progress