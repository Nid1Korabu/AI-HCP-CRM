from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.services.search_service import search_interactions

router = APIRouter()


@router.get("/{hcp_name}")
def search(hcp_name: str, db: Session = Depends(get_db)):

    results = search_interactions(
        db,
        hcp_name
    )

    response = []

    for item in results:
        response.append(
            {
                "id": item.id,
                "hcp_name": item.hcp_name,
                "interaction_type": item.interaction_type,
                "date": item.date,
                "time": item.time,
                "attendees": item.attendees,
                "topics_discussed": item.topics_discussed,
                "materials_shared": item.materials_shared,
                "samples_distributed": item.samples_distributed,
                "sentiment": item.sentiment,
                "outcomes": item.outcomes,
                "follow_up_actions": item.follow_up_actions,
            }
        )

    return response