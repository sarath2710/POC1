from pydantic import BaseModel, Field
from typing import Optional

class ExtractedData(BaseModel):
    """
    Structured output extracted from HS Code retrieval.
    """
    hs_code: str = Field(..., description="The HS code identifier (e.g., 851762900002)")
    description: str = Field(..., description="Long English description of the HS code")
    duty_percentage: Optional[str] = Field(
        None, description="Applicable duty or tariff percentage (if available)"
    )
