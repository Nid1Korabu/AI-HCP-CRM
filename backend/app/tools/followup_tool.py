from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.core.llm import llm


def generate_followup(db: Session, hcp_name: str):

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

Latest Interaction

Doctor : {interaction.hcp_name}

Interaction Type : {interaction.interaction_type}

Topics Discussed : {interaction.topics_discussed}

Sentiment : {interaction.sentiment}

Outcome : {interaction.outcomes}

Follow-up : {interaction.follow_up_actions}

Suggest the best next follow-up in 2 short sentences.
"""

    response = llm.invoke(prompt)

    return response.content.strip()