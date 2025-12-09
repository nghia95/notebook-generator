from dotenv import load_dotenv
from google.adk.agents.llm_agent import LlmAgent

math_agent = LlmAgent(
    model="gemini-2.0-flash",
    name="math_agent",
    description="Answer questions about mathematics",
    instruction="You are an expert in mathematics. You answer questions about math and explain the calculation process"
)

root_agent = math_agent