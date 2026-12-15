import os
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-2")
AWS_PROFILE = "medistock"

# Existing authentication table
USERS_TABLE = "MediStockUsers"

# New M3 tables
USER_INFO_TABLE = "MediStock_Users"
INVENTORY_TABLE = "MediStock_Inventory"
SNS_TOPIC_ARN = os.getenv("SNS_TOPIC_ARN")