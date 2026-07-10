from sqlalchemy.orm import Session

from app.models.interaction import Interaction


def search_interactions(db: Session, query: str):
    """
    Search interactions by HCP name.
    """

    interactions = (
        db.query(Interaction)
        .filter(
            Interaction.hcp_name.ilike(f"%{query}%")
        )
        .all()
    )

    return interactions