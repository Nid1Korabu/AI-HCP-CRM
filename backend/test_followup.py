from app.tools.followup_recommendation import (
    followup_recommendation
)

interaction = {
    "hcp_name": "Dr. Rajesh",
    "topics_discussed": "CardioX",
    "sentiment": "Positive",
    "outcomes": "Interested in prescribing"
}

print(
    followup_recommendation(interaction)
)