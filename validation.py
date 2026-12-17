def validate_task_title(title):
    try:
        if not isinstance(title, str):
            raise ValueError("Task title must be text")
        if len(title.strip()) == 0:
            raise ValueError("Task title cannot be empty")
        return True, None
    except ValueError as e:
        return False, str(e)


def validate_task_description(description):
    try:
        if not isinstance(description, str):
            raise ValueError("Description must be text")
        if len(description.strip()) == 0:
            raise ValueError("Description cannot be empty")
        if len(description) > 500:
            raise ValueError("Description cannot exceed 500 characters")
        return True, None
    except ValueError as e:
        return False, str(e)


def validate_due_date(due_date):
    try:
        if not isinstance(due_date, str):
            raise ValueError("Due date must be text")
        if len(due_date.strip()) == 0:
            raise ValueError("Due date cannot be empty")
        return True, None
    except ValueError as e:
        return False, str(e)