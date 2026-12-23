
import json


def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Version 2.0 deployed automatically!",
            "project": "AWS Lambda CI/CD Pipeline",
            "author": "Julius Otega",
            "version": "2.0",
            "deployment": "Automated using GitHub Actions",
            "environment": "Development"
        })
    }

