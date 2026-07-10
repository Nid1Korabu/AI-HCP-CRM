from sqlalchemy.orm import Session
from app.models.interaction import Interaction


def search_hcp(db: Session, hcp_name: str):

    return (
        db.query(Interaction)
        .filter(
            Interaction.hcp_name.ilike(
                f"%{hcp_name}%"
            )
        )
        .all()
    )