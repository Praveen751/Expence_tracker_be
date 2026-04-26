import os

## Database settings
MONGODB = "EXPENCE_TRACKER"
MONGO_PORT = 27017
REDIS_PORT = 6379
MONGO_IP_ADDRESS = "127.0.0.1"


BUCKET_PATH = os.path.join(os.getcwd(),"Bucket")
os.makedirs(BUCKET_PATH,exist_ok=True)
BUCKET_PATH = os.path.abspath(BUCKET_PATH)


HTTP_URL = "http://127.0.0.1:3307/"


#### collections
USER_COLLECTION = "users"
ACCOUNTS_COLLECTION = "accounts"
TRANSACTIONS_COLLECTION = "transactions"






KEY="123456"
# EXPIRE_TIME=3600 #in Seconds 
EXPIRE_TIME = None



DATE_FORMAT = "%Y-%m-%d %H:%M:%S.%f"





