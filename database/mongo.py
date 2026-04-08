from pymongo import MongoClient

_db = None

def init_mongo(app):
    global _db
    client = MongoClient(app.config["MONGO_URI"])
    _db = client[app.config["MONGO_DB_NAME"]]
    print("[MongoDB] Connected")

def get_db():
    return _db
