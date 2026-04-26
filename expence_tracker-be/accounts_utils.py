from main_helper import *
from constants import *
from datetime import datetime

mongo_obj = MongoDBHelper()


def add_account_util(data):

    print (data,"data")
    user_id= data.get("user_id")
    account_name= data.get("account_name")
    type= data.get("type") 
    balance= data.get("balance")
    currency= data.get("currency")

    if not account_name or not type:
        return "both acount name and account type requird", [], 400
    
    if not user_id :
        return "user id requird", [], 400
    
      
    account_collection = mongo_obj.read_collection(ACCOUNTS_COLLECTION)

    if account_collection.find_one({"user_id":ObjectId(user_id),"account_name": account_name, "type": type}):
        return "account already exists",account_name,404
    
    account_data ={
        "user_id":ObjectId(user_id),
        "account_name": account_name,
        "type": type,
        "balance":balance,
        "currency":currency,
        "created_at": datetime.utcnow()
    }

    account = account_collection.insert_one(account_data)

    return "account created successful", {
        # "account_id": str(account["_id"]),
    
    }, 200


def update_account_util(data):
    account_id= data.get("account_id")
    user_id= data.get("user_id")
    account_name= data.get("account_name")
    type= data.get("type") 
    balance= data.get("balance")
    currency= data.get("currency")


    account_collection = mongo_obj.read_collection(ACCOUNTS_COLLECTION)

    account_detils = account_collection.find_one({"_id": ObjectId(account_id)})

    if not account_detils:
        return " account not found", [], 404
    
    account_data = {}

    if account_name:
        account_data["account_name"] = account_name

    if type:
        account_data["type"] = type

    if balance:
            account_data["balance"] = balance

    if currency:
            account_data["currency"] = currency

    account_collection.update_one({
         {"_id":ObjectId(account_id)},
         {"$set": account_data}
    })

    return "account updated successfully",str(account_id), 200   


def delete_account_util(data):
    account_id= data.get("account_id")

    if not account_id:
         return "accound is required",[],400
    
    account_collection = mongo_obj.read_collection(ACCOUNTS_COLLECTION)

    account_details = account_collection.find_one({"_id": ObjectId(account_id)})

    if not account_details:
         return "account not found", [],400
    
    account_collection.delete_one({"_id":ObjectId(account_id)})

    return "account deleted sucessfully", [],200



def get_all_accounts_util(data):
    user_id = data.get("user_id")

    if not user_id:
        return "user id required", [], 400

    account_collection = mongo_obj.read_collection(ACCOUNTS_COLLECTION)

    accounts = list(account_collection.find({"user_id": ObjectId(user_id)}))

    for acc in accounts:
        acc["_id"] = str(acc["_id"])
        acc["user_id"] = str(acc["user_id"])
        if "created_at" in acc:
            acc["created_at"] = acc["created_at"].isoformat()

    return "accounts fetched successfully", accounts, 200