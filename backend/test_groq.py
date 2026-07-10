from app.langgraph.agent import llm

response = llm.invoke("Say Hello")

print(response.content)