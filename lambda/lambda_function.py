
import json


def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Hello from GitHub Actions!",
            "project": "AWS Lambda CI/CD Pipeline",
            "author": "Julius Otega",
            "version": "1.0"
        })
    }

