from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, EmailStr, conint, constr
from typing import Optional

app = FastAPI()

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: conint(gt=18, lt=120)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={'status_code': 422, 'error_type': 'ValidationError', 'details': exc.errors()})

@app.post('/register')
async def register(user: User):
    return {'message': 'User registered successfully', 'username': user.username, 'email': user.email, 'age': user.age, 'phone': user.phone}

@app.get('/user/{username}')
async def get_user(username: str):
    if len(username) < 3:
        raise HTTPException(status_code=400, detail='Username too short')
    return {'username': username, 'status': 'found'}

