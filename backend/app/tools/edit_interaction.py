import json
import re

from app.core.llm import llm


def edit_interaction(current_data, instruction):

    prompt = f"""
You are editing an existing CRM interaction.

Current Interaction:

{json.dumps(current_data, indent=2)}

User Request:

{instruction}

Rules:
- Update ONLY the requested fields.
- Keep all other fields exactly the same.
- Return ONLY valid JSON.
- Do NOT return markdown.
- Do NOT explain anything.
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    # Remove markdown if present
    content = re.sub(r"```json", "", content)
    content = re.sub(r"```", "", content)
    content = content.strip()

    return json.loads(content)