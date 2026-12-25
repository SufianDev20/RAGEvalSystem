from .indexing import vector_store
from langchain.tools import tool

last_retrieved_context = []


@tool
def collection_info(query: str) -> str:
    """
    Search the PDF knowledge base and return relevant information for the user's question

    Args:
        query (str): Input the User query question.

    Returns:
        str: return the string containing the information for the answer
    """
    global last_retrieved_context
    docs = vector_store.similarity_search(query=query, k=3)
    last_retrieved_context = [doc.page_content for doc in docs]
    return "\n\n".join(last_retrieved_context)
