from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
import os
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
COLLECTION_NAME = "hs_code_collection"

# Connect to Qdrant
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# 1️ Check collection info
collection_info = client.get_collection(collection_name=COLLECTION_NAME)
print("Collection info:", collection_info)

# 2️ Count total points
count_info = client.count(collection_name=COLLECTION_NAME)
print(f"Total points in collection: {count_info.count}")

# 3️ Retrieve and preview some points
points = client.scroll(
    collection_name=COLLECTION_NAME,
    limit=1,  # number of records to preview
    with_payload=True
)
for p in points[0]:
    print(p)
