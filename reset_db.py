from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["superhero_game"]
collection = db["superheroes"]

result = collection.delete_many({})
print(f"Deleted {result.deleted_count} documents.")

client.close()