import pymongo


def get_database():
    uri = "mongodb://nraboy:password1234@localhost:27017/admin?authSource=admin"
    client = pymongo.MongoClient(uri)

    db = client["mydatabase"]
    col = db["customers"]

    result = col.insert_one({"name": "gaby", "address": "bbbb 24"})
    print("Inserted:", result.inserted_id)
