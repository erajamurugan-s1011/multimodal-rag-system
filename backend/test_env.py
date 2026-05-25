from dotenv import load_dotenv
import os

load_dotenv()

print("AWS KEY:", os.getenv("AWS_ACCESS_KEY_ID"))
print("AWS REGION:", os.getenv("AWS_REGION"))