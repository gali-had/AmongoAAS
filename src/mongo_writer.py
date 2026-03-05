import pymongo


def write_to_mongo():
    uri = "mongodb://nraboy:password1234@localhost:27017/admin?authSource=admin"
    client = pymongo.MongoClient(uri)

    db = client["mydatabase"]
    col = db["customers"]

    result = col.insert_one({"name": "mati", "address": "aaaa 25"})
    print("Inserted:", result.inserted_id)
