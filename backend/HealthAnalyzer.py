import json
import boto3
from datetime import datetime, timezone
from decimal import Decimal

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
dynamodb = boto3.resource("dynamodb", region_name="ap-southeast-2")

table = dynamodb.Table("AnalysisData")

MODEL_ID = "amazon.nova-lite-v1:0"


def lambda_handler(event, context):

    body = json.loads(event["body"])

    questions = body["questions"]
    temperature = body["temperature"]

    prompt = f"""
    Analyze these health survey responses:

    Questions and answers:
        {json.dumps(questions)}

    Local temperature: {temperature} Celsius.

    Return only JSON in this format:

    {{
        "health_point": 7,
        "statements": [
            "Positive observation",
            "Negative observation",
            "Wellness suggestion"
        ]
    }}

    health_point must be between 1 and 10.
    Statements should be based on the provided answers.
    Do not diagnose medical conditions.
    """

    result = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 1500,
            "temperature": 0.2
        }
    )

    output = result["output"]["message"]["content"][0]["text"]

    print("BEDROCK OUTPUT:", repr(output))

    output = output.strip()

    if output.startswith("```"):
        output = output.split("\n", 1)[1]
        output = output.rsplit("```", 1)[0].strip()

    analysis = json.loads(output)

    now = datetime.now(timezone.utc)

    utc_date = now.strftime("%Y-%m-%d")
    utc_timestamp = now.isoformat().replace("+00:00", "Z")

    table.put_item(
        Item={
            "date": utc_date,
            "timestamp": utc_timestamp,
            "health_point": analysis["health_point"],
            "statements": analysis["statements"],
            "temperature": Decimal(str(temperature))
        }
    )

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "success": True,
            "message": "Analysis saved successfully."
        })
    }