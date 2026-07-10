import json

from langchain_core.messages import HumanMessage, SystemMessage

from app.langgraph.agent import llm
from app.prompts.system_prompt import SYSTEM_PROMPT


def log_interaction(user_input: str):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_input)
    ]

    response = llm.invoke(messages)

    content = response.content.strip()

    # Remove markdown code blocks if present
    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    try:
        return json.loads(content)

    except Exception as e:
        return {
            "error": str(e),
            "raw_response": response.content
        }