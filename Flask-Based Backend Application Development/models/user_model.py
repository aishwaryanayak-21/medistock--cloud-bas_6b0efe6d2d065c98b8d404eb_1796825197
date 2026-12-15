from services.dynamodb import users_table
from werkzeug.security import generate_password_hash, check_password_hash
from botocore.exceptions import ClientError


class UserModel:

    @staticmethod
    def register_user(name, email, password, role="staff"):
        try:
            user = {
                "name": name,
                "email": email,
                "password": generate_password_hash(password),
                "role": role
            }

            users_table.put_item(
                Item=user,
                ConditionExpression="attribute_not_exists(email)"
            )

            return True, "Registration successful!"

        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                return False, "Email already registered!"

            return False, "Database error occurred."

    @staticmethod
    def get_user_by_email(email):
        response = users_table.get_item(
            Key={"email": email}
        )

        return response.get("Item")

    @staticmethod
    def verify_password(stored_hash, password):
        return check_password_hash(stored_hash, password)