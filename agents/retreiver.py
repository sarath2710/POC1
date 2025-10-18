from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv
from typing import Optional
from pydantic import BaseModel, Field
from models.extracted_model import ExtractedData
# Load environment variables
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
COLLECTION_NAME = "hs_code_collection"

# Connect to Qdrant
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)




def get_by_hs_code(collection_name, hs_code) -> Optional[ExtractedData]:
    scroll_offset = None

    while True:
        points, scroll_offset = client.scroll(
            collection_name=collection_name,
            limit=100,
            with_payload=True,
            offset=scroll_offset
        )

        if not points:
            break

        for p in points:
            payload = p.payload or {}
            if str(payload.get("NewHSCode")) == str(hs_code):
                # Map payload fields into ExtractedData model
                return ExtractedData(
                    hs_code=payload.get("NewHSCode"),
                    description=payload.get("LongDescEn", "No description available"),
                    duty_percentage=payload.get("DutyPercentage")
                )

        if scroll_offset is None:
            break

    return None

