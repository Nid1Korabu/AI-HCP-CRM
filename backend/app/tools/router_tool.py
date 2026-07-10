import re

from app.core.llm import llm


def route_tool(user_input):

    text = user_input.lower()

    # ------------------------
    # DELETE
    # ------------------------
    if any(word in text for word in [
        "delete",
        "remove",
        "erase"
    ]):
        return "delete"

    # ------------------------
    # EDIT
    # ------------------------
    if any(word in text for word in [
        "change",
        "update",
        "edit",
        "modify"
    ]):
        return "edit"

    # ------------------------
    # SUMMARY
    # ------------------------
    if any(word in text for word in [
        "summary",
        "summarize",
        "summarise",
        "overall"
    ]):
        return "summary"

    # ------------------------
    # SEARCH
    # ------------------------
    if any(word in text for word in [
        "show",
        "search",
        "find",
        "history",
        "display"
    ]):
        return "search"
    

    # ------------------------
    # VALIDATE
    # ------------------------
    if "validate" in text:
        return "validate"

    # ------------------------
    # PRODUCT
    # ------------------------
    if "recommend" in text or "product" in text:
        return "product"

    # ------------------------
    # FOLLOWUP QUESTION
    # ------------------------
    if (
        "what should i do next" in text
        or "next step" in text
        or "next action" in text
    ):
        return "followup"

    # ------------------------
    # LOG
    # ------------------------
    if (
        "met dr" in text
        or "meeting" in text
        or "discussed" in text
        or "interaction" in text
        or "yesterday" in text
    ):
        return "log"

    # ------------------------
    # Fallback to LLM
    # ------------------------
    prompt = f"""
You are a routing AI.

Choose ONLY one tool.

Available tools:

log
edit
search
summary
validate
followup
product
delete

User:

{text}

Return ONLY one word.
"""

    response = llm.invoke(prompt)

    return response.content.strip().lower()