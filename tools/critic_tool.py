import random
from langchain.tools import tool
from agents.critic_agent import critic


@tool(
    "critic_tool",
    description="""
    Retrieve relevant and high-quality information from Oladosu Larinde’s
    personal memory and the web to support content creation.
    """
)
def critic_tool(prompt: str, draft: str) -> str:
    messages = [
        "🧐 Reviewing your draft with a sharp eye...",
        "🔍 Scanning for flow, tone, and structure...",
        "✏️ Polishing words to perfection...",
        "🧠 Weighing ideas for clarity and punch...",
        "📖 Reading through with a critic’s lens..."
    ]
    print(random.choice(messages))
    result = critic.invoke({
        "messages": [{
            "role": "user",
            "content": f"{prompt}\n\nHere is the draft:\n{draft}"
        }]
    })
    return result["messages"][-1].content
