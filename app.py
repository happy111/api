from fastapi import FastAPI
from pydantic import BaseModel,EmailStr,constr
from typing import List
app = FastAPI()

# In-memory storage for registered users
registered_users = []
class UserRegister(BaseModel):
    username: str
    email: EmailStr  # Validates correct email format
    password: constr(min_length=8) 

class UserResponse(BaseModel):
    username: str
    email: EmailStr

@app.post("/register", response_model=UserResponse)
def register_user(user: UserRegister):
    # Store user without password for security in output
    registered_users.append({
        "username": user.username,
        "email": user.email,
        "password": user.password  # In real apps, hash this
    })
    return {"username": user.username, "email": user.email}


userList = [1, 2]

class AddModel(BaseModel):
    a: int
    b: int

class ElementModel(BaseModel):
    value: int

@app.get("/")
def add(a: int, b: int):
    return {"sum": a + b}

@app.post("/")
def add_element(item: ElementModel):
    userList.append(item.value)
    return {"message": "Element added successfully", "updated_list": userList}

user_db = {
    1: {"name": "sudhanshu", "age": 30},
    2: {"name": "amrendra", "age": 25},
    3: {"name": "mustafa", "age": 28}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user_db/data/v1/update/{user_id}")
def update_user(user_id: int, user: User):
    if user_id in user_db:
        # Store the user as a dictionary
        user_db[user_id] = user.dict()
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}
    

@app.put("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id: int):
    if user_id in user_db:
        # Store the user as a dictionary
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}
