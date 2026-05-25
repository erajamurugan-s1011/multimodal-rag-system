import boto3
import json

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

body = json.dumps({
    "inputText": "running shoes for sports"
})

response = client.invoke_model(
    modelId="amazon.titan-embed-text-v2:0",
    body=body
)

result = json.loads(
    response["body"].read()
)

print("Embedding length:", len(result["embedding"]))
print("First 10 values:", result["embedding"][:10])