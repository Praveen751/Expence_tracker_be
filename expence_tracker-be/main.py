from fastapi import FastAPI, Request, Depends, Form, File, UploadFile
from models import *
from main_utils import *
from user_utils import add_user_utils,delete_user_utils,update_user_utils
from accounts_utils import add_account_util,delete_account_util,get_all_accounts_util,update_account_util
from transactions_util import add_transaction_utils, update_transaction_util,get_all_transaction_util,delete_transaction_util
app = FastAPI()


################ auth apis #######################

@app.post("/auth/login/")
async def login(login: Login):
    payload = login.dict()

    message, response, status_code = login_utils(payload)

    return {
        "message": message,
        "data": response,
        "status_code": status_code
    }

@app.post("/auth/logout/")
async def login(login: Login):
    payload = login.dict()

    message, response, status_code = logout_utils(payload)

    return {
        "message": message,
        "data": response,
        "status_code": status_code
    }


################ user apis #######################

@app.post("/user/add_user/")
async def add_user(user: User):
    payload = user.dict()

    message, response, status_code = add_user_utils(payload)

    return {
        "message": message,
        "data": response,
        "status_code": status_code
    }


@app.put("/user/update_user/")
async def add_user(user: User):
    payload = user.dict()

    message, response, status_code = update_user_utils(payload)

    return {
        "message": message,
        "data": response,
        "status_code": status_code
    }


@app.delete("/user/delete_user/{user_id}")
async def delete_user(user_id : str):
    payload = {"user_id" : user_id}

    message, response, status_code = delete_user_utils(payload)

    return {
        "message": message,
        "data": response,
        "status_code": status_code
    }


################ account apis #######################

@app.post("/accounts/add_account/")
async def add_accounts(account : CreateAccount):
    payload = account.dict()

    message, response, status_code = add_account_util(payload)

    return{
        "message": message,
        "response" : response,
        "status_code": status_code,
    }


@app.get("/accounts/get_all_accounts/{user_id}/")
async def get_all_accounts(user_id : str):
    payload = {"user_id" : user_id}
    print(payload)
    message, response, status_code = get_all_accounts_util(payload)

    return{
        "message":message,
        "response": response,
        "status_code":status_code
    }
    

@app.put("/accounts/update_account/")
async def update_account(update_account: UpdateAccount):
    payload = update_account.dict()

    message, response, status_code = update_account_util(payload)

    return{
        "message":message,
        "response":response,
        "status_code":status_code
    }


@app.delete("/accounts/delete_account/{account_id}")
async def delete_account(account_id : str):
    payload= {"account_id" : account_id}

    message, response,status_code = delete_account_util(payload)

    return{
        "message":message,
        "response":response,
        "status_code":status_code
    }



################ transaction apis #######################
@app.post("/transactions/add_transaction/")
async def add_transaction_transaction( 
     user_id: str = Form(...),
    account_id: str = Form(...),
    type: str = Form(...),
    amount: float = Form(...),
    note: Optional[str] = Form(None),
    tags: Optional[List[str]] = Form(None),
    payment_method: Optional[str] = Form(None),
    transaction_date: Optional[str] = Form(None),
    attachments: Optional[List[UploadFile]] = File(None)
):
    payload = transaction.dict()

    message, response,status_code = add_transaction_utils(payload)

    return{
        "message":message,
        "response":response,
        "status_code":status_code
    }



@app.get("/transactions/get_all_transactions/{user_id}/")
async def get_all_accounts(user_id : str):
    payload = {"user_id" : user_id}

    message, response, status_code = get_all_transaction_util(payload)

    return{
        "message":message,
        "response": response,
        "status_code":status_code
    }
    

# @app.put("/accounts/update_account/")
# async def update_account(update_account: UpdateAccount):
#     payload = update_account.dict()

#     message, response, status_code = update_account_util(payload)

#     return{
#         "message":message,
#         "response":response,
#         "status_code":status_code
#     }


@app.delete("/transactions/delete_transactions/{transaction_id}")
async def delete_transactions(transaction_id : str):
    payload= {"transaction_id" : transaction_id}

    message, response,status_code = delete_transaction_util(payload)

    return{
        "message":message,
        "response":response,
        "status_code":status_code
    }

