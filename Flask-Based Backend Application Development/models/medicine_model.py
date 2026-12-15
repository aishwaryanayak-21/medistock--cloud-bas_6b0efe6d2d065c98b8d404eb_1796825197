from services.dynamodb import inventory_table
from uuid import uuid4
from decimal import Decimal
from botocore.exceptions import ClientError


class MedicineModel:

    @staticmethod
    def add_medicine(
        medicine_name,
        quantity,
        price,
        expiry_date,
        batch_number,
        threshold,
        category,
        unit
    ):

        try:
            medicine = {
                "medicine_id": str(uuid4()),
                "medicine_name": medicine_name,
                "quantity": int(quantity),
                "price": Decimal(str(price)),
                "expiry_date": expiry_date,
                "batch_number": batch_number,
                "threshold": int(threshold),
                "category": category,
                "unit": unit
            }

            inventory_table.put_item(
                Item=medicine,
                ConditionExpression="attribute_not_exists(medicine_id)"
            )

            return True, medicine

        except ClientError:
            return False, "Database error occurred."

    @staticmethod
    def get_all_medicines():

        try:
            response = inventory_table.scan()

            return True, response.get("Items", [])

        except ClientError:
            return False, "Database error occurred."

    @staticmethod
    def get_medicine_by_id(medicine_id):

        try:
            response = inventory_table.get_item(
                Key={"medicine_id": medicine_id}
            )

            medicine = response.get("Item")

            if medicine:
                return True, medicine

            return False, "Medicine not found."

        except ClientError:
            return False, "Database error occurred."

    @staticmethod
    def update_medicine(medicine_id, data):

        try:
            update_expression = (
                "SET medicine_name = :name, "
                "quantity = :quantity, "
                "price = :price, "
                "expiry_date = :expiry, "
                "batch_number = :batch, "
                "threshold = :threshold, "
                "category = :category, "
                "#unit = :unit"
            )

            response = inventory_table.update_item(
                Key={"medicine_id": medicine_id},
                UpdateExpression=update_expression,
                ExpressionAttributeNames={
                    "#unit": "unit"
                },
                ExpressionAttributeValues={
                    ":name": data["medicine_name"],
                    ":quantity": int(data["quantity"]),
                    ":price": Decimal(str(data["price"])),
                    ":expiry": data["expiry_date"],
                    ":batch": data["batch_number"],
                    ":threshold": int(data["threshold"]),
                    ":category": data["category"],
                    ":unit": data["unit"]
                },
                ConditionExpression="attribute_exists(medicine_id)",
                ReturnValues="ALL_NEW"
            )

            return True, response["Attributes"]

        except ClientError:
            return False, "Database error occurred."


    @staticmethod
    def reduce_stock(medicine_id, quantity):

        try:
            amount = int(quantity)

            if amount <= 0:
                return False, "Reduction quantity must be greater than zero."

            response = inventory_table.update_item(
                Key={"medicine_id": medicine_id},
                UpdateExpression="SET quantity = quantity - :amount",
                ConditionExpression=(
                    "attribute_exists(medicine_id) AND quantity >= :amount"
                ),
                ExpressionAttributeValues={
                    ":amount": amount
                },
                ReturnValues="ALL_NEW"
            )

            return True, response["Attributes"]

        except ValueError:
            return False, "Invalid reduction quantity."

        except ClientError as error:
            error_code = error.response["Error"]["Code"]

            if error_code == "ConditionalCheckFailedException":
                return False, "Medicine not found or insufficient stock."

            return False, "Database error occurred."

    @staticmethod
    def delete_medicine(medicine_id):

        try:
            response = inventory_table.delete_item(
                Key={"medicine_id": medicine_id},
                ConditionExpression="attribute_exists(medicine_id)",
                ReturnValues="ALL_OLD"
            )

            return True, response.get("Attributes")

        except ClientError as error:
            error_code = error.response["Error"]["Code"]

            if error_code == "ConditionalCheckFailedException":
                return False, "Medicine not found."

            return False, "Database error occurred."


    @staticmethod
    def get_low_stock_medicines():

        try:
            response = inventory_table.scan()

            medicines = response.get("Items", [])

            low_stock_medicines = [
                medicine for medicine in medicines
                if int(medicine.get("quantity", 0)) <= int(medicine.get("threshold", 0))
            ]

            return True, low_stock_medicines

        except ClientError:
            return False, "Database error occurred."
