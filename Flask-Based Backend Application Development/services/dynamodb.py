import boto3
from config import (
    AWS_REGION,
    AWS_PROFILE,
    USERS_TABLE,
    USER_INFO_TABLE,
    INVENTORY_TABLE
)

# Connect to AWS
session = boto3.Session(
    profile_name=AWS_PROFILE,
    region_name=AWS_REGION
)

# Create DynamoDB resource
dynamodb = session.resource("dynamodb")

# Existing authentication table
users_table = dynamodb.Table(USERS_TABLE)

# New M3 user information table
user_info_table = dynamodb.Table(USER_INFO_TABLE)

# New medicine inventory table
inventory_table = dynamodb.Table(INVENTORY_TABLE)