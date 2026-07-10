from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.core.llm import llm


def generate_summary(db: Session, hcp_name: str):

    interactions = (
        db.query(Interaction)
        .filter(
            Interaction.hcp_name.ilike(f"%{hcp_name}%")
        )
        .all()
    )

    if not interactions:
        return "No interaction history found."

    history = ""

    for interaction in interactions:
        history += f"""
Date: {interaction.date}
Type: {interaction.interaction_type}
Topics: {interaction.topics_discussed}
Sentiment: {interaction.sentiment}
Outcome: {interaction.outcomes}

"""

    prompt = f"""
You are an AI Pharmaceutical CRM Assistant.

Below is the interaction history with a doctor.

{history}

Write a concise summary in 4-6 lines.

Mention:
- overall relationship
- important discussions
- sentiment
- recommended next action
"""

    response = llm.invoke(prompt)

    return response.content.strip()