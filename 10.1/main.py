from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class CustomExceptionA(Exception):
    pass

class CustomExceptionB(Exception):
    pass

class ErrorResponse(BaseModel):
    status_code: int
    error_type: str
    message: str

@app.exception_handler(CustomExceptionA)
async def handler_a(request: Request, exc: CustomExceptionA):
    return JSONResponse(status_code=400, content=ErrorResponse(status_code=400, error_type='CustomExceptionA', message='Custom error A occurred').dict())

@app.exception_handler(CustomExceptionB)
async def handler_b(request: Request, exc: CustomExceptionB):
    return JSONResponse(status_code=404, content=ErrorResponse(status_code=404, error_type='CustomExceptionB', message='Custom error B occurred').dict())

@app.get('/resource/{resource_id}')
async def get_resource(resource_id: int):
    if resource_id < 0:
        raise CustomExceptionA()
    if resource_id > 100:
        raise CustomExceptionB()
    return {'resource_id': resource_id, 'data': f'Resource data for {resource_id}'}

@app.get('/validate/{value}')
async def validate_value(value: int):
    if value == 0:
        raise CustomExceptionA()
    if value % 2 != 0:
        raise CustomExceptionB()
    return {'message': 'Value is valid', 'value': value}
