from app.langgraph.graph import graph

result = graph.invoke(
    {
        "user_input": """
Yesterday I met Dr. Rajesh.

We discussed CardioX.

He was interested.

Follow up next Monday.
""",
        "tool": None,
        "response": None
    }
)

print(result)