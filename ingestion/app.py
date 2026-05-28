import json
import uuid
import boto3
import os
import hashlib
import base64

from datetime import datetime


sqs = boto3.client("sqs")
s3 = boto3.client("s3")

QUEUE_URL = os.environ["QUEUE_URL"]
BUCKET_NAME = os.environ["BUCKET_NAME"]


def lambda_handler(event, context):

    try:

        body = json.loads(event["body"])

        ticket_id = str(uuid.uuid4())

        timestamp = datetime.utcnow().isoformat()
        attachment_url = None

        if body.get("attachment"):

            file_content = base64.b64decode(
                body["attachment"]
            )

            file_name = f"{ticket_id}.txt"

            s3.put_object(
                Bucket=BUCKET_NAME,
                Key=file_name,
                Body=file_content
            )

            attachment_url = (
                f"s3://{BUCKET_NAME}/{file_name}"
            )

        ticket_event = {
            "ticketId": ticket_id,
            "customerName": body.get("customerName"),
            "customerEmail": body.get("customerEmail"),
            "subject": body.get("subject"),
            "message": body.get("message"),
            "attachmentUrl": attachment_url,
            "status": "RECEIVED",
            "createdAt": timestamp,
            "updatedAt": timestamp
        }

        dedup_string = (
            f"{body.get('customerEmail')}-"
            f"{body.get('subject')}-"
            f"{body.get('message')}"
        )

        dedup_id = hashlib.sha256(
            dedup_string.encode()
        ).hexdigest()

        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps(ticket_event),
            MessageGroupId="tickets",
            MessageDeduplicationId=dedup_id
        )

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Ticket queued successfully",
                "ticketId": ticket_id
            })
        }

    except Exception as e:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }