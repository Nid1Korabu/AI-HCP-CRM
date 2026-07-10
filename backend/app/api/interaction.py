from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.langgraph.graph import graph

from app.services.interaction_service import create_interaction
from app.services.edit_service import (
    get_latest_interaction,
    update_interaction,
)
from app.services.delete_service import delete_latest_interaction

from app.tools.search_hcp import search_hcp
from app.tools.extract_hcp_name import extract_hcp_name
from app.tools.followup_tool import generate_followup
from app.tools.product_recommendation import product_recommendation



from app.tools.search_hcp import search_hcp
from app.tools.extract_hcp_name import extract_hcp_name
from app.tools.generate_summary import generate_summary




router = APIRouter()


@router.post("/log")
def log_interaction(payload: dict, db: Session = Depends(get_db)):

    result = graph.invoke(
        {
            "user_input": payload["message"],
            "tool": None,
            "response": None
        }
    )

    tool = result["tool"]

    # LOG
    if tool == "log":

        saved = create_interaction(
            db,
            result["response"]
        )

        return {
            "tool": tool,
            "result": saved
        }

    # EDIT
    elif tool == "edit":

        interaction = get_latest_interaction(db)

        if interaction is None:
            return {
                "message": "No interaction found."
            }

        updated = update_interaction(
            db,
            interaction,
            result["response"]
        )

        return {
            "tool": tool,
            "result": updated
        }

    # SEARCH
    elif tool == "search":

        name = extract_hcp_name(
            payload["message"]
        )

        data = search_hcp(
            db,
            name
        )

        return {
            "tool": tool,
            "result": data
        }

    # DELETE
    elif tool == "delete":

        deleted = delete_latest_interaction(db)

        return {
            "tool": tool,
            "result": deleted
        }



    # SUMMARY
    elif tool == "summary":

        name = extract_hcp_name(
            payload["message"]
        )

        summary = generate_summary(
                db,
        name
        )

        return {
            "tool": tool,
            "result": summary
        }



    # FOLLOWUP
    elif tool == "followup":

        name = extract_hcp_name(
            payload["message"]
        )

        recommendation = generate_followup(
            db,
            name
        )

        return {
            "tool": tool,
            "result": recommendation
        }

    # PRODUCT
    elif tool == "product":

        name = extract_hcp_name(
            payload["message"]
        )

        recommendation = product_recommendation(
            db,
            name
        )

        return {
            "tool": tool,
            "result": recommendation
        }



    # VALIDATE
    elif tool == "validate":

        return {
            "tool": tool,
            "result": result["response"]
        }



    else:

        return {
            "message": "Unknown tool."
        }