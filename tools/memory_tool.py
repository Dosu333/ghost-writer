from langchain.tools import tool
from memory.store import vector_store


@tool(
    name="retrieve_personal_info",
    description=(
        "Retrieve relevant personal information about Oladosu Larinde from his"
        "resume, stories and documents to help a writer agent produce LinkedIn"
        "posts or research content."
    ),
)
def retrieve_personal_info(query: str):
    """
    Search the vector store for relevant personal information
    based on a query.
    """
    retrieved_docs = vector_store.similarity_search(query, k=4)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs
