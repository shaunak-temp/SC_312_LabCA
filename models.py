from pydantic import BaseModel, Field

class UserRegister(BaseModel):
    email: str
    password: str = Field(min_length=6)
    role: str = "user"

class UserLogin(BaseModel):
    email: str
    password: str

class Task(BaseModel):
    task: str