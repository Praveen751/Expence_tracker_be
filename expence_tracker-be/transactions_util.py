from main_helper import *
from constants import *
import os
import cv2
import numpy as np

mongo_obj = MongoDBHelper()



import os
import cv2
import numpy as np
import uuid


def add_transaction_utils(data):
    user_id = data.get("user_id")
    account_id = data.get("account_id")
    type_ = data.get("type")
    amount = data.get("amount")
    note = data.get("note")
    tags = data.get("tags")
    payment_method = data.get("payment_method")
    transaction_date = data.get("transaction_date")
    attachments = data.get("attachments")

    if not user_id:
        return "user id required", [], 400

    if not account_id or not type_:
        return "Account and Type is required", [], 400

    attachment_urls = []

    if attachments:
        safe_user_id = str(user_id).replace("/", "_")

        folder_path = os.path.join(
            BUCKET_PATH,
            "transaction_attachments",
            safe_user_id
        )
        os.makedirs(folder_path, exist_ok=True)

        for attachment in attachments:
            filename = attachment.filename.lower()

            allowed_image_ext = (".png", ".jpg", ".jpeg")
            allowed_pdf_ext = (".pdf",)

            file_bytes = attachment.file.read()

            unique_filename = f"{uuid.uuid4()}_{filename}"
            file_path = os.path.join(folder_path, unique_filename)

            if filename.endswith(allowed_image_ext):
                image_np = cv2.imdecode(
                    np.frombuffer(file_bytes, np.uint8),
                    cv2.IMREAD_COLOR
                )

                if image_np is None:
                    return "Failed to read image", "", 400

                if not cv2.imwrite(file_path, image_np):
                    return "Failed to save image", "", 500

            elif filename.endswith(allowed_pdf_ext):
                try:
                    with open(file_path, "wb") as f:
                        f.write(file_bytes)
                except Exception as e:
                    return f"Failed to save PDF: {str(e)}", "", 500

            else:
                return "Invalid file type. Only images and PDFs allowed", "", 400

            attachment_urls.append(
                file_path.replace(BUCKET_PATH, HTTP_URL).replace("\\", "/")
            )

    transaction_collection = mongo_obj.read_collection(TRANSACTIONS_COLLECTION)

    transaction_data = {
        "user_id": user_id,
        "account_id": account_id,
        "type": type_,
        "amount": amount,
        "note": note,
        "tags": tags,
        "payment_method": payment_method,
        "transaction_date": transaction_date,
        "attachment_urls": attachment_urls
    }

    result = transaction_collection.insert_one(transaction_data)

    return "transaction added successfully", {
        "transaction_id": str(result.inserted_id)
    }, 200



def update_transaction_util(data):
    account_id= data.get("account_id")
    user_id= data.get("user_id")
    account_name= data.get("account_name")
    type= data.get("type") 
    balance= data.get("balance")
    currency= data.get("currency")


    account_collection = mongo_obj.read_collection(ACCOUNTS_COLLECTION)

    account_detils = account_collection.find_one({"_id": ObjectId(account_id)})

    if not account_detils:
        return " account not found", [], 400
    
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


def delete_transaction_util(data):
    transaction_id= data.get("transaction_id")

    if not transaction_id:
         return "transaction id is required",[],400
    
    transaction_collection = mongo_obj.read_collection(TRANSACTIONS_COLLECTION)

    transaction_details = transaction_collection.find_one({"_id": ObjectId(transaction_id)})

    if not transaction_details:
         return "transaction not found", [],400
    
    transaction_collection.delete_one({"_id":ObjectId(transaction_id)})

    return "account deleted sucessfully", [],200



def get_all_transaction_util(data):
    user_id = data.get("user_id")

    if not user_id:
         return "user id required",[],400
    
    transaction_collection = mongo_obj.read_collection(TRANSACTIONS_COLLECTION)

    transactions = list(transaction_collection.find({"user_id": ObjectId(user_id)}))

    for transaction in transactions:
         transaction["_id"] = str(transaction["_id"])


    return "transaction fetched successfully", transactions, 200