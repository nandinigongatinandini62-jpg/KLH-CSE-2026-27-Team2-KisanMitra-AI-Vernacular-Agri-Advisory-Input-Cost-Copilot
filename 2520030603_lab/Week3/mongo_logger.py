
import os
from pymongo import MongoClient
from datetime import datetime, timezone
from pymongo.errors import PyMongoError


class MongoLogger:

    def __init__(self):

        mongo_uri = os.getenv("MONGODB_URI")

        if not mongo_uri:
            raise ValueError("MONGODB_URI not found in .env")

        self.client = MongoClient(
            mongo_uri,
            serverSelectionTimeoutMS=5000,
            connectTimeoutMS=5000,
            socketTimeoutMS=10000
        )

        # Check Atlas connection
        self.client.admin.command("ping")

        print("Connected to MongoDB Atlas successfully!")

        self.db = self.client["llm_monitoring"]

        self.collection = self.db["call_logs"]

    def log_call(self, log_data):

        log_data["timestamp"] = datetime.now(timezone.utc)

        self.collection.insert_one(log_data)

        print("Call details saved in MongoDB Atlas!")

    def close(self):

        self.client.close()
