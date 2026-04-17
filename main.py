from fastapi import FastAPI
from models import UserRegister, UserLogin, Task
from auth import register_user, login_user, get_user_from_token
from tasks import create_task, view_tasks, delete_task
from database import users_db

app = FastAPI()

@app.post("/register")
def register(user: UserRegister):
    register_user(user.email, user.password, user.role)
    return {"message": "Registered"}

@app.post("/login")
def login(user: UserLogin):
    return login_user(user.email, user.password)

@app.post("/task")
def add_task(token: str, task: Task):
    user = get_user_from_token(token)
    create_task(user, task.task)
    return {"message": "Task added"}

@app.get("/tasks")
def get_tasks(token: str):
    user = get_user_from_token(token)
    return view_tasks(user)

@app.delete("/tasks")
def delete_all(token: str):
    user = get_user_from_token(token)
    role = users_db[user]["role"]
    return delete_task(user, role)