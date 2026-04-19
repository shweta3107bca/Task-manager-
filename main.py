from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class user(BaseModel):
    name: str
db = []

@app.post("/add")
def add_user(user: user):
    db.append(user.name)
    return {"status": "success", "user": db}
@app.get("/users")
def get_users():
    return {"users": db} 
@app.post("/add-user")
def add_user(user_name: str):
    db.append(user_name)
    return {"message": "Data saved successfuly", "all_users": db} 


