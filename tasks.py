from fastapi import HTTPException
from database import tasks_db, users_db
from logger import log_event

def create_task(user, task):
    tasks_db.append({"user": user, "task": task})
    log_event(f"Task created by {user}")

def view_tasks(user):
    return [t for t in tasks_db if t["user"] == user]

def delete_task(user, role):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete")

    tasks_db.clear()
    log_event(f"All tasks deleted by admin {user}")