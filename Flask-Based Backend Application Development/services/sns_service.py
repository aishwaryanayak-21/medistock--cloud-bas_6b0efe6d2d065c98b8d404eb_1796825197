from services.dynamodb import session
from config import SNS_TOPIC_ARN

sns_client = session.client("sns")


def publish_notification(subject, message):

    if not SNS_TOPIC_ARN:
        raise ValueError("SNS Topic ARN is not configured.")

    response = sns_client.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=subject,
        Message=message
    )

    return response


def send_low_stock_alert(medicine):

    if not medicine:
        raise ValueError("Medicine information is missing.")

    medicine_name = medicine.get("medicine_name", "Unknown Medicine")
    batch_number = medicine.get("batch_number", "N/A")
    quantity = int(medicine.get("quantity", 0))
    threshold = int(medicine.get("threshold", 0))

    if quantity > threshold:
        return None

    subject = f"Low Stock Alert: {medicine_name}"

    message = f"""
MediStock - Low Stock Notification

Medicine Name: {medicine_name}
Batch Number: {batch_number}
Current Quantity: {quantity}
Minimum Stock Threshold: {threshold}

Alert: Medicine stock has reached or fallen below
the predefined threshold.

Please review the inventory.
"""

    return publish_notification(subject, message)