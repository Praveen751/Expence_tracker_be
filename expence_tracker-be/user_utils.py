from main_helper import *
from constants import *
from auth import hash_password, verify_password, create_token
from datetime import datetime

mongo_obj = MongoDBHelper()



######## add User ######
def add_user_utils(data):
    email = data.get("email")
    user_name = data.get("user_name")
    password = data.get("password")
    confirm_password = data.get("confirm_password")

    if not email :
        return "Email is required", None, 400

    if not password:
        return "password is required", None, 400

    if not user_name:
        return "user_name is required", None, 400

    if password != confirm_password:
        return "Passwords do not match", None, 400

    user_collection = mongo_obj.read_collection(USER_COLLECTION)

    if user_collection.find_one({"email": email}):
        return "User already exists with the this mail id", None, 400

    # hash password (FIXED: using auth.py)
    hashed_password = hash_password(password)

    user_data = {
        "email": email,
        "user_name": user_name, 
        "password": hashed_password,
         "created_at": datetime.utcnow()
        # "updated_at": ISODate()
    }

    user_collection.insert_one(user_data)

    return "User created successfully", None, 200

########### update user ##############
def update_user_utils(data):
    email = data.get("email")
    user_name = data.get("user_name")

    if not email:
        return "Email is required", None, 400

    user_collection = mongo_obj.read_collection(USER_COLLECTION)

    # check user exists
    user = user_collection.find_one({"email": email})

    if not user:
        return "User not found", None, 404

    update_fields = {}

    if user_name:
        update_fields["user_name"] = user_name

    if not update_fields:
        return "Nothing to update", None, 400

    user_collection.update_one(
        {"email": email},
        {"$set": update_fields}
    )

    return "User updated successfully", None, 200

########### delete user ##############
def delete_user_utils(data):
    user_id = data.get("user_id")

    if not user_id:
        return "user_id is required", None, 400
    
    user_collection = mongo_obj.read_collection(USER_COLLECTION)

    user = user_collection.find_one({"_id":ObjectId(user_id)})

    if not user:
        return "user not found", None, 404
    
    user_collection.delete_one({"_id": ObjectId(user_id)})

    return "User deleted successfully", None, 200
