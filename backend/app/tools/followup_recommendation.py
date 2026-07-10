from app.core.llm import llm


def followup_recommendation(interaction_data):

    prompt = f"""
You are a pharmaceutical CRM assistant.

Based on this interaction:

{interaction_data}

Suggest the best follow-up action.

Return ONLY a short recommendation.
"""

    response = llm.invoke(prompt)

    return response.content.strip()