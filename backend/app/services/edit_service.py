from sqlalchemy.orm import Session

from app.models.interaction import Interaction


def get_latest_interaction(db: Session):

    return (
        db.query(Interaction)
        .order_by(Interaction.id.desc())
        .first()
    )


def update_interaction(db: Session, interaction, updated_data):

    interaction.hcp_name = updated_data["hcp_name"]
    interaction.interaction_type = updated_data["interaction_type"]
    interaction.date = updated_data["date"]
    interaction.time = updated_data["time"]
    interaction.attendees = updated_data["attendees"]
    interaction.topics_discussed = updated_data["topics_discussed"]
    interaction.materials_shared = updated_data["materials_shared"]
    interaction.samples_distributed = updated_data["samples_distributed"]
    interaction.sentiment = updated_data["sentiment"]
    interaction.outcomes = updated_data["outcomes"]
    interaction.follow_up_actions = updated_data["follow_up_actions"]

    db.commit()

    db.refresh(interaction)

    return interaction