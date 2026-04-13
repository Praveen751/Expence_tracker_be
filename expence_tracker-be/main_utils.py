from main_helper import *
from constants import *
import bcrypt
import jwt
import datetime

mongo_obj=MongoDBHelper()


SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"

def generate_access_token(data: dict):
    payload = data.copy()

    # token expiry time (e.g. 30 minutes)
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(minutes=30)

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def add_user_utils(data):
    print("dataaa", data)
    email = data.get("email")
    password = data.get("password")
    confirm_password = data.get("confirm_password")

    # compare pass and conf_pass
    if password != confirm_password:
        return "Passwords do not match", None, 400
    
    user_details_collection = mongo_obj.read_collection(USER_COLLECTION)
    user_details = user_details_collection.find_one({"email":email,})

    if user_details:
        print(user_details, " ::: user_details ::: ")
        return "User already exists", None, 400

    # generate hash pass
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    # 4. Prepare user data
    user_data = {
        "email": email,
        "password": hashed_password.decode("utf-8")  
    }

    # Insert into DB
    user_details_collection.insert_one(user_data)

    return "User created successfully",[], 200


def login_utils(data):
    email = data.get("email")
    password = data.get("password")

    # prevent crash
    if not email or not password:
        return "Email and password required", [], 400

    user_details_collection = mongo_obj.read_collection(USER_COLLECTION)
    user_details = user_details_collection.find_one({"email": email})

    if not user_details:
        return "User does not exist", [], 400

    stored_hash = user_details["password"]

    is_valid = bcrypt.checkpw(
        password.encode("utf-8"),
        stored_hash.encode("utf-8")
    )

    if not is_valid:
        return "Invalid password", [], 401

    token = generate_access_token({
        "email": user_details["email"],
        "user_id": str(user_details["_id"])
    })

    user_details.pop("password")
    user_details["_id"] = str(user_details["_id"])

    return "Login successful", {
        "email": user_details["email"],
        "access_token": token
    }, 200