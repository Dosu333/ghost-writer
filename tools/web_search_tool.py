from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import tool

search = DuckDuckGoSearchRun()


@tool(
    "web_search",
    description="""Use this to find fresh information, news, or trends from
                    the web."""
)
def web_search(query):
    results = search.invoke(query)
    return results[:1000]
