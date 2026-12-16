from datetime import datetime

def validate_task_title(title):
    if len(title.strip()) == 0:
        return False, "Task title cannot be empty."
    return True, ""

def validate_task_description(description):
    if len(description) > 200:
        return False, "Description is too long."
    return True, ""

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Invalid date format. Please use YYYY-MM-DD."