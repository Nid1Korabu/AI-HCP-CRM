from langgraph.graph import StateGraph, END

from app.langgraph.state import CRMState

from app.tools.router_tool import route_tool
from app.tools.log_interaction import log_interaction
from app.tools.edit_interaction import edit_interaction
from app.tools.followup_recommendation import followup_recommendation
from app.tools.delete_tool import delete_tool

from app.tools.generate_summary import generate_summary


from app.tools.validate_interaction import validate_interaction



def validate_node(state: CRMState):

    state["response"] = validate_interaction(
        state["user_input"]
    )

    return state



def router(state: CRMState):

    tool = route_tool(state["user_input"])

    state["tool"] = tool

    return state


def log_node(state: CRMState):

    state["response"] = log_interaction(
        state["user_input"]
    )

    return state


def edit_node(state: CRMState):

    current_data = {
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

    state["response"] = edit_interaction(
        current_data,
        state["user_input"]
    )

    return state


def search_node(state: CRMState):

    state["response"] = state["user_input"]

    return state


def followup_node(state: CRMState):

    state["response"] = followup_recommendation(
        state["user_input"]
    )

    return state


def product_node(state: CRMState):

    state["response"] = state["user_input"]

    return state




def summary_node(state: CRMState):

    state["response"] = state["user_input"]

    return state


def delete_node(state: CRMState):

    state["response"] = delete_tool(
        state["user_input"]
    )

    return state


def decide_tool(state: CRMState):

    if state["tool"] == "validate":
        return "validate"
    


    if state["tool"] == "log":
        return "log"

    if state["tool"] == "edit":
        return "edit"

    if state["tool"] == "search":
        return "search"

    if state["tool"] == "followup":
        return "followup"

    if state["tool"] == "product":
        return "product"

    if state["tool"] == "delete":
        return "delete"
    

    if state["tool"] == "summary":
        return "summary"

    return "log"


builder = StateGraph(CRMState)

builder.add_node("router", router)
builder.add_node("log", log_node)
builder.add_node("edit", edit_node)
builder.add_node("search", search_node)
builder.add_node("followup", followup_node)
builder.add_node("product", product_node)
builder.add_node("delete", delete_node)



builder.add_node("summary", summary_node)
builder.add_edge("summary", END)
builder.add_node("validate", validate_node)



builder.set_entry_point("router")

builder.add_conditional_edges(
    "router",
    decide_tool
)

builder.add_edge("log", END)
builder.add_edge("edit", END)
builder.add_edge("search", END)
builder.add_edge("followup", END)
builder.add_edge("product", END)
builder.add_edge("delete", END)

builder.add_edge("validate", END)

graph = builder.compile()