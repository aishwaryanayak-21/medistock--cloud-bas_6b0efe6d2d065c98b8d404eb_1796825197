from services.dynamodb import users_table

try:
    print("MediStock DynamoDB connection successful!")
    print("Table status:", users_table.table_status)

except Exception as e:
    print("DynamoDB connection failed:", e)