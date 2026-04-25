from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Fake DB (in-memory list)
users_db = []

# Request body model
class User(BaseModel):
    id: int
    name: str
    email: str

# -------------------------------
# CREATE → POST
# -------------------------------
@app.post("/users")
def create_user(user: User):
    users_db.append(user)
    return {"message": "User created", "user": user}

# -------------------------------
# READ ALL → GET
# -------------------------------
@app.get("/users", response_model=List[User])
def get_users():
    return users_db

# -------------------------------
# READ ONE → GET by ID
# -------------------------------
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    return {"error": "User not found"}

# -------------------------------
# UPDATE → PUT
# -------------------------------
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(users_db):
        if user.id == user_id:
            users_db[index] = updated_user
            return {"message": "User updated", "user": updated_user}
    return {"error": "User not found"}

# -------------------------------
# DELETE → DELETE
# -------------------------------
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            users_db.remove(user)
            return {"message": "User deleted"}
    return {"error": "User not found"}