import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-southeast-2"
)

table = dynamodb.Table("AnalysisData")


def decimal_serializer(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError


def lambda_handler(event, context):

    try:
        items = []

        response = table.scan()
        items.extend(response["Items"])

        while "LastEvaluatedKey" in response:
            response = table.scan(
                ExclusiveStartKey=response["LastEvaluatedKey"]
            )
            items.extend(response["Items"])

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
            },
            "body": json.dumps(
                {
                    "success": True,
                    "data": items
                },
                default=decimal_serializer
            )
        }

    except Exception as e:
        print(f"Error retrieving analysis: {str(e)}")

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
            },
            "body": json.dumps({
                "success": False,
                "message": "Unable to retrieve analysis data"
            })
        }