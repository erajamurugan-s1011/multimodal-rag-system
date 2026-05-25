import os
import json
import boto3
from dotenv import load_dotenv

load_dotenv()

client = boto3.client(
    "bedrock-runtime",
    region_name=os.getenv(
        "AWS_REGION"
    )
)


def create_titan_embedding(text):

    body = json.dumps({

        "inputText": text

    })

    response = client.invoke_model(

        modelId="amazon.titan-embed-text-v2:0",

        body=body

    )

    response_body = json.loads(

        response["body"].read()

    )

    return response_body[
        "embedding"
    ]