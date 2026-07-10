from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.core.llm import llm


def product_recommendation(db: Session, hcp_name: str):

    interaction = (
        db.query(Interaction)
        .filter(
            Interaction.hcp_name.ilike(f"%{hcp_name}%")
        )
        .order_by(Interaction.id.desc())
        .first()
    )

    if interaction is None:
        return "No previous interaction found."

    prompt = f"""
You are an AI Pharmaceutical CRM Assistant.

Doctor Name:
{interaction.hcp_name}

Last Interaction Type:
{interaction.interaction_type}

Topics Discussed:
{interaction.topics_discussed}

Sentiment:
{interaction.sentiment}

Outcome:
{interaction.outcomes}

Recommend ONE suitable pharmaceutical product or promotional material
for the next meeting.

Explain why in 2 short sentences.
"""

    response = llm.invoke(prompt)

    return response.content.strip()