from app.core.llm import llm
import json
import re


def validate_interaction(message):

    prompt = f"""
You are validating a CRM interaction.

Interaction:

{message}

Check whether it contains enough information.

Required fields:

- Doctor name
- Interaction type
- Discussion topic
- Outcome or follow-up

Return ONLY valid JSON in this format:

{{
    "valid": true,
    "message": "Interaction is complete."
}}

OR

{{
    "valid": false,
    "message": "Mention exactly what information is missing."
}}
"""

    response = llm.invoke(prompt)

    content = response.content

    content = re.sub(r"```json", "", content)
    content = re.sub(r"```", "", content)

    return json.loads(content)