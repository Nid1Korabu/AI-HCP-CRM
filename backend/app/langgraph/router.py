from app.core.llm import llm


def decide_tool(user_input: str):

    prompt = f"""
You are a routing AI.

Your job is to select EXACTLY ONE tool.

Available tools:

1. log
Use when the user is logging a new interaction.

2. edit
Use when the user wants to change or update an existing interaction.

3. search
Use when the user wants to view previous interactions or search for an HCP.

4. followup
Use when the user asks:
- What should I do next?
- Suggest next action
- Recommend follow up
- Next visit
- Follow-up recommendation

5. product
Use when the user asks about:
- Product recommendation
- Which medicine to discuss
- What product should I promote

User Request:

{user_input}

Return ONLY ONE WORD.

Allowed values:

log
edit
search
followup
product
"""

    response = llm.invoke(prompt)

    return response.content.strip().lower()