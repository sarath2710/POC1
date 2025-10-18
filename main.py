from agents.retreiver import get_by_hs_code
from agents.verification_agent import run_verification_agent
from models.input_model import InputData
from models.state_model import AgentState
import os
from dotenv import load_dotenv

# Initialize agent state
agent_state = AgentState()

# Load environment variables
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
COLLECTION_NAME = "hs_code_collection"

# --- Define manual input (simulating UI input) ---
input_data = InputData(
    hs_code="10121900001",
    goods_description="Apparatus for calling, alerting or paging",
    duty_percentage = "7",
    reason="Test goods description"
)

# Store input in agent state
agent_state.input_data = input_data

# --- Retrieve HS code data from Qdrant ---
hs_code_to_search = agent_state.input_data.hs_code
retrieved_data = get_by_hs_code(COLLECTION_NAME, hs_code_to_search)

# --- Store retrieved data back into agent state ---
if retrieved_data:
    agent_state.extracted_data = retrieved_data 
    print("----- Agent state created successfully:")
    print(agent_state.model_dump_json(indent=4))
else:
    print(f"----- No records found for HS code {hs_code_to_search}")


if agent_state.extracted_data:
    verification_report = run_verification_agent(agent_state)
    print("\n----- Verification Report:")
    print(verification_report)
