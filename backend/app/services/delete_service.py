from sqlalchemy.orm import Session

from app.models.interaction import Interaction


def delete_latest_interaction(db: Session):

    interaction = (
        db.query(Interaction)
        .order_by(Interaction.id.desc())
        .first()
    )

    if interaction is None:
        return None

    db.delete(interaction)

    db.commit()

    return {
        "message": "Interaction deleted successfully."
    }