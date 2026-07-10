from app.langgraph.router import decide_tool

tests = [
    "Yesterday I met Dr. Rajesh",
    "Change sentiment to Neutral",
    "Show Dr Rajesh interactions",
    "What should I do next?",
    "Recommend another product"
]

for t in tests:
    print("Input :", t)
    print("Tool  :", decide_tool(t))
    print()