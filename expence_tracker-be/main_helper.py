from pymongo import MongoClient
from constants import *
from bson import ObjectId
import json



def singleton(cls):
	instances = {}

	def get_instance(*args, **kwargs):
		if cls not in instances:
			instances[cls] = cls(*args, **kwargs)
		return instances[cls]

	return get_instance



@singleton
class MongoDBHelper:
	def __init__(self):
		# print("test")
		self.client = MongoClient(f'mongodb://{MONGO_IP_ADDRESS}:{MONGO_PORT}', serverSelectionTimeoutMS=50000, socketTimeoutMS=50000)

		self.db = self.client[MONGODB]
		# return self.db
	
	def read_collection(self, collection):
		db = self.client[MONGODB]
		return db[collection]

