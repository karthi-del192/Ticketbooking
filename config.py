from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["explor"]

users       = db["users"]
bookings    = db["bookings"]
reviews_col = db["reviews"]