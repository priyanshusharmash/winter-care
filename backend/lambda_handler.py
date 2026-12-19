import json
import boto3
from botocore.exceptions import ClientError

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)
dynamodb=boto3.resource("dynamodb")
counterTable=dynamodb.Table("CallTracker")

MODEL_ID = "amazon.nova-lite-v1:0"


def lambda_handler(event, context):

    try:
        dynamodbResponse = counterTable.update_item(
            Key={"id":1},
            UpdateExpression="ADD callCount :inc",
            ConditionExpression="attribute_exists(id) and callCount < :limit",
            ExpressionAttributeValues={
                ":inc":1,
                ":limit":5
            },
            ReturnValues="UPDATED_NEW"
        )

        prompt = """
            You are a health information collection assistant.

            Generate EXACTLY 8 simple survey questions to collect information about a person's current health status.
            Requirements:
            1. Questions must collect actual health information.
            2. Every question must use single-select.
            3. Include these topics:
                - Body temperature
                - Current symptoms
                - Sleep duration
                - Appetite
                - Daily water intake
                - Energy level
                - Pain or discomfort
                - Overall health feeling
            4. Keep questions simple and understandable.
            5. Include units wherever appropriate.
            6. Do not diagnose medical conditions.
            7. Do not ask medical knowledge questions.
            8. Each question must have 3-6 meaningful options.
            9. Options must be mutually exclusive.
            10. Do not include explanations outside the JSON.

            Return ONLY valid JSON in this exact structure:

            {
                "questions": [
                    {
                        "question": "What is your current body temperature?",
                        "options": [
                            "Below 36°C",
                            "36°C - 37°C",
                            "37.1°C - 38°C",
                            "38.1°C - 39°C",
                            "Above 39°C",
                            "I have not measured it"
                        ]
                    }
                ]
            }

            Make sure the final response contains exactly 8 questions.
            """

        response = bedrock.converse(
            modelId=MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"text": prompt}
                    ]
                }
            ],
            inferenceConfig={
                "maxTokens": 2000,
                "temperature": 0.3
            }
        )

        answer = response["output"]["message"]["content"][0]["text"]
        answer = answer.strip()

        if answer.startswith("```json"):
            answer = answer[len("```json"):]
        elif answer.startswith("```"):
            answer = answer[len("```"):]
        if answer.endswith("```"):
            answer = answer[:-3]
        answer = answer.strip()

        result = json.loads(answer)

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "success": True,
                "result": result
            })
        }
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return {
                "statusCode": 429,
                "body": "Request limit exceeded"
            }

        raise
    except Exception as e:

        print("Error:", str(e))

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "success": False,
                "message": "Unable to generate assessment"
            })
        }
