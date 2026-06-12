from datetime import datetime


def validate_task_title(title):
    # Must not be empty after removing spaces
    return len(title.strip()) > 0


def validate_task_description(description):
    # Description can be optional but should not be totally empty
    return len(description.strip()) > 0


def validate_due_date(due_date):
    try:
        # Expect format: YYYY-MM-DD
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
