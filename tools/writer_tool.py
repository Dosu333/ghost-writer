import random
from langchain.tools import tool
from agents.writer_agent import writer


@tool("writer_tool", description="Use this tool to write a LinkedIn post")
def writer_tool(prompt: str, research_resource: str) -> str:
    messages = [
        "✍️ Crafting your next viral post...",
        "🧠 Brewing words and wisdom...",
        "🚀 Turning ideas into a masterpiece...",
        "🎧 Gathering thoughts, shaping your story...",
        "🪶 Writing in progress..."
    ]
    print(random.choice(messages))
    result = writer.invoke({
        "messages": [{
            "role": "user",
            "content": f"""{prompt}\n\nHere is some research that may help:\n
                        {research_resource}"""
        }]
    })
    return result["messages"][-1].content
