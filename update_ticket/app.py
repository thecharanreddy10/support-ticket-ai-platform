import json
import boto3


dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("tickets-table-charan")


def lambda_handler(event, context):

    try:

        ticket_id = event["pathParameters"]["ticketId"]

        body = json.loads(event["body"])

        new_status = body.get("status")

        response = table.update_item(

            Key={
                "ticketId": ticket_id
            },

            UpdateExpression="SET #s = :status",

            ExpressionAttributeNames={
                "#s": "status"
            },

            ExpressionAttributeValues={
                ":status": new_status
            },

            ReturnValues="ALL_NEW"
        )

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Ticket updated successfully",
                "updatedTicket": response["Attributes"]
            })
        }

    except Exception as e:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }