from app.tools.edit_interaction import edit_interaction

current = {
    "hcp_name": "Dr. Rajesh",
    "interaction_type": "Meeting",
    "date": "Yesterday",
    "time": "",
    "attendees": "",
    "topics_discussed": "CardioX",
    "materials_shared": "",
    "samples_distributed": "",
    "sentiment": "Positive",
    "outcomes": "Interested",
    "follow_up_actions": "Next Monday"
}

result = edit_interaction(
    current,
    "Change sentiment to Neutral and follow up next Friday."
)

print(result)