import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv(override=True)
mongo_uri = os.getenv("MONGODB_URI")

if not mongo_uri:
    print("Error: MONGODB_URI not found in .env")
else:
    print("Testing connection to MongoDB...")
    try:
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("MongoDB connection successful!")
        db = client["llm_monitoring"]
        collection = db["api_usage"]
        count = collection.count_documents({})
        print(f"Current documents in 'api_usage' collection: {count}")
        client.close()
    except Exception as e:
        print(f"Connection failed: {e}")
