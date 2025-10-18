import pandas as pd
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
from sentence_transformers import SentenceTransformer
from tqdm import tqdm
import os
from dotenv import load_dotenv

load_dotenv()

# Load Qdrant details from .env
QDRANT_URL = os.getenv("QDRANT_URL", "https://9093f791-eec2-4660-8cfc-113af02abea0.europe-west3-0.gcp.cloud.qdrant.io:6333")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY", None)
COLLECTION_NAME = "hs_code_collection"

# Initialize Qdrant client
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# Load embedding model (you can use any suitable one)
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def create_qdrant_collection(vector_size: int):
    """Create a Qdrant collection if not exists"""
    existing = client.get_collections().collections
    existing_names = [col.name for col in existing]
    
    if COLLECTION_NAME not in existing_names:
        client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=qmodels.VectorParams(
                size=vector_size,
                distance=qmodels.Distance.COSINE
            )
        )
        print(f"✅ Created collection: {COLLECTION_NAME}")
    else:
        print(f"ℹ️ Collection '{COLLECTION_NAME}' already exists.")

# def ingest_excel_to_qdrant(excel_path: str):
#     """Read Excel data and store it in Qdrant"""
#     df = pd.read_excel(excel_path)
#     print(f"📄 Loaded {len(df)} records from {excel_path}")

#     # Create embeddings
#     print("🔢 Generating embeddings...")
#     texts = df.apply(lambda row: f"HS Code: {row['hs_code']}, Description: {row['description']}", axis=1)
#     embeddings = embedding_model.encode(texts.tolist(), show_progress_bar=True)

#     # Create collection if needed
#     create_qdrant_collection(vector_size=embeddings.shape[1])

#     # Prepare points for Qdrant
#     points = []
#     for i, row in tqdm(df.iterrows(), total=len(df)):
#         points.append(
#             qmodels.PointStruct(
#                 id=i,
#                 vector=embeddings[i].tolist(),
#                 payload={
#                     "hs_code": str(row["hs_code"]),
#                     "description": str(row["description"]),
#                     "chapter": str(row.get("chapter", "")),
#                     "duty_rate": str(row.get("duty_rate", ""))
#                 }
#             )
#         )

#     # Upload to Qdrant
#     print("📤 Uploading data to Qdrant...")
#     client.upsert(collection_name=COLLECTION_NAME, points=points)
#     print("✅ Data successfully uploaded to Qdrant!")

def ingest_excel_to_qdrant(excel_path: str):
    """Read Excel data and store all columns in Qdrant"""
    import pandas as pd
    from tqdm import tqdm

    # 1️⃣ Load Excel
    df = pd.read_excel(excel_path)
    print(f"📄 Loaded {len(df)} records from {excel_path}")

    # 2️⃣ Generate embeddings using a text field (here we use all columns concatenated)
    print("🔢 Generating embeddings...")
    texts = df.apply(lambda row: " | ".join([str(val) for val in row.values]), axis=1)
    embeddings = embedding_model.encode(texts.tolist(), show_progress_bar=True)

    # 3️⃣ Create Qdrant collection if it doesn't exist
    create_qdrant_collection(vector_size=embeddings.shape[1])

    # 4️⃣ Prepare points with all columns as payload
    points = []
    for i, row in tqdm(df.iterrows(), total=len(df)):
        payload = row.to_dict()  # Automatically include all columns
        # Convert all values to strings to avoid serialization issues
        payload = {k: str(v) for k, v in payload.items()}

        points.append(
            qmodels.PointStruct(
                id=i,
                vector=embeddings[i].tolist(),
                payload=payload
            )
        )

    # 5️⃣ Upload to Qdrant
    print("----- Uploading data to Qdrant...")
    client.upsert(collection_name=COLLECTION_NAME, points=points)
    print("----- Data successfully uploaded to Qdrant!")
