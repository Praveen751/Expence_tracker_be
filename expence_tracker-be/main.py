from fastapi import FastAPI, Request, Response 
from main_utils import *

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.post("/auth/login/")    
async def read_root(request: Request):
    payload =await request.json() 
    print(":::::",payload)
    message, response, status_code = login_utils(payload)
    return message, response, status_code


@app.post("/user/add_user/")
async def add_user(requset: Request):
    payload = await requset.json()

    message, response, status_code = add_user_utils(payload)

    return message, response, status_code 
 