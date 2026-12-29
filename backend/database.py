import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "smart_family_expense")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB_NAME]

# MongoDB Collections
users_col = db["users"]
families_col = db["families"]
family_members_col = db["family_members"]
expenses_col = db["expenses"]
expense_shares_col = db["expense_shares"]
income_col = db["income"]
notifications_col = db["notifications"]

# Unique indexes
users_col.create_index("email", unique=True)
notifications_col.create_index("event_key", unique=True)