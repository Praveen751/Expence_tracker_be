from main_helper import *
from constants import *
from auth import hash_password, verify_password, create_token

mongo_obj = MongoDBHelper()




####### login #############
def login_utils(data):
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return "Email and password required", None, 400

    user_collection = mongo_obj.read_collection(USER_COLLECTION)

    user = user_collection.find_one({"email": email})

    if not user:
        return "User does not exist", None, 400

    # verify password (FIXED)
    if not verify_password(password, user["password"]):
        return "Invalid password", None, 401

    # create JWT (FIXED: single system)
    token = create_token({
        "email": user["email"],
        "user_id": str(user["_id"])
    })

    return "Login successful", {
        "email": user["email"],
        "user_id": str(user["_id"]),
        "access_token": token
    }, 200


def logout_utils(data):
    return "","",200