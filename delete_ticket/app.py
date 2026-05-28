import json
import boto3


dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("tickets-table-charan")


def lambda_handler(event, context):

    try:

        ticket_id = event["pathParameters"]["ticketId"]

        table.delete_item(
            Key={
                "ticketId": ticket_id
            }
        )

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Ticket deleted successfully",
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