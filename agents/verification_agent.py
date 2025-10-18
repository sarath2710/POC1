from openai import OpenAI
import os
from dotenv import load_dotenv
from models.state_model import AgentState

load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def run_verification_agent(agent_state: AgentState) -> str:
    """
    Verify user input vs extracted data using reason and return a short verification report.
    """

    input_data = agent_state.input_data
    extracted_data = agent_state.extracted_data

    if not input_data or not extracted_data:
        return "Missing required data for verification."

    # Build prompt
    prompt = f"""
    You are a verification agent.
    Compare the user-provided data with the extracted standard data below.

    User Input:
    HS Code: {input_data.hs_code}
    Description: {input_data.goods_description}
    Duty Percentage: {input_data.duty_percentage}
    Reason: {input_data.reason}

    Extracted Data:
    HS Code: {extracted_data.hs_code}
    Description: {extracted_data.description}
    Duty Percentage: {extracted_data.duty_percentage}

    Instructions:
    1. Focus primarily on verifying the field(s) mentioned in the reason.
    2. Then check other fields for correctness.
    3. Assume extracted data is correct and standard.
    4. Provide a short conversational report, below 80 words, clearly stating correctness and discrepancies.
    5. If you got any miss match, produce corrective measures to be taken.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-4-turbo"
        messages=[
            {"role": "system", "content": "You are a concise data verification assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=400
    )

    result = response.choices[0].message.content.strip()
    return result
