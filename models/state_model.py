from pydantic import BaseModel
from typing import Optional
from models.input_model import InputData
from models.extracted_model import ExtractedData

class AgentState(BaseModel):
    input_data: Optional[InputData] = None
    extracted_data: Optional[ExtractedData] = None
