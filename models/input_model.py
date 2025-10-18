from pydantic import BaseModel, Field
from typing import Optional

class InputData(BaseModel):
    """Pydantic model to validate and structure user input."""
    hs_code: str = Field(..., description="HS Code for the goods")
    goods_description: str = Field(..., description="Description of the goods")
    duty_percentage: Optional[str] = Field(
        None, description="Applicable duty or tariff percentage (if available)"
    ),
    reason: str = Field(..., description="Reason for classification or query")
