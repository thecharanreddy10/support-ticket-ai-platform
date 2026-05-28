import json
import boto3


dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("tickets-table-charan")


def lambda_handler(event, context):

    try:

        for record in event["Records"]:

            body = json.loads(record["body"])

            table.put_item(Item=body)

            print("Stored ticket:", body["ticketId"])

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Tickets stored successfully"
            })
        }

    except Exception as e:

        print("ERROR:", str(e))

        raise 