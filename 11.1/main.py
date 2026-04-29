from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from itertools import count

app = FastAPI()
db = {}
_counter = count(1)

class UserCreate(BaseModel):
    username: str
    email: str
    age: int

@app.post('/users', status_code=201)
def create_user(user: UserCreate):
    uid = next(_counter)
    db[uid] = user.model_dump()
    return {'id': uid, **db[uid]}

@app.get('/users/{user_id}')
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail='User not found')
    return {'id': user_id, **db[user_id]}

@app.get('/users')
def get_all_users():
    return [{'id': uid, **data} for uid, data in db.items()]

@app.delete('/users/{user_id}', status_code=204)
def delete_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail='User not found')
    db.pop(user_id)
    return None

