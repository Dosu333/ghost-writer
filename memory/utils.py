from memory.store import vector_store


def test_query(query: str, k: int = 3):
    results = vector_store.similarity_search(query, k=k)
    for doc in results:
        print(f"📘 Source: {doc.metadata}\n{doc.page_content[:300]}\n---")
