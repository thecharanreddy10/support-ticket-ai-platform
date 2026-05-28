import json
import boto3


dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("tickets-table-charan")


def lambda_handler(event, context):

    try:

        ticket_id = event["pathParameters"]["ticketId"]

        response = table.get_item(
            Key={
                "ticketId": ticket_id
            }
        )

        item = response.get("Item")

        if not item:

            return {
                "statusCode": 404,
                "body": json.dumps({
                    "message": "Ticket not found"
                })
            }

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(item)
        }

    except Exception as e:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }