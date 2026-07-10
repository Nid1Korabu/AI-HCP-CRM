from app.core.llm import llm


def delete_tool(user_input):

    prompt = f"""
User said:

{user_input}

If the user wants to delete an interaction,
reply with ONLY:

DELETE
"""

    response = llm.invoke(prompt)

    return response.content.strip()