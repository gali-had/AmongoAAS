import pymongo


def write_to_mongo(db_name):
    uri = "mongodb://nraboy:password1234@localhost:27017/admin?authSource=admin"
    client = pymongo.MongoClient(uri)

    db = client["mydatabase"]
    col = db["db_name"]

    result = col.insert_one({"name": "mati", "address": "aaaa 25"})
    return result.inserted_id
