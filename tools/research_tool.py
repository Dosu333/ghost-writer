import random
from langchain.tools import tool
from agents.research_agent import researcher


@tool(
    "research_tool",
    description="""
    Retrieve relevant and high-quality information from Oladosu Larinde’s
    personal memory and the web to support content creation.
    """
)
def research_tool(query: str) -> str:
    messages = [
        "🔎 Digging deep into the web of ideas...",
        "🧭 Exploring trends and hidden insights...",
        "📚 Scanning sources for golden nuggets...",
        "🕵️‍♂️ Doing a quick intel sweep...",
        "🧠 Gathering fresh insights just for you..."
    ]
    print(random.choice(messages))

    result = researcher.invoke({
        "messages": [{
            "role": "user",
            "content": query
        }]
    })
    return result["messages"][-1].content
