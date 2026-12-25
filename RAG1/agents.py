import RAG1.tools as t1
from .prompts import system_agent_prompts
from langchain_openrouter import ChatOpenRouter
from .tools import collection_info
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.messages import HumanMessage
from .objects import Answer
from typing import Dict

llm = ChatOpenRouter(model="Openrouter/free", temperature=0.0)
agent = create_agent(
    model=llm,
    tools=[collection_info],
    system_prompt=system_agent_prompts,
    response_format=ToolStrategy(Answer),
)


def ask(question: str) -> Dict:
    """
    Answer the user question about the pdf

    Args:
        question (str): User provided question to get answer

    Returns:
        dict: returns the user question.
    """
    t1.last_retrieved_context = []
    result = agent.invoke({"messages": [HumanMessage(content=question)]})
    structured_response = result.get("structured_response")
    if structured_response is None:
        raise RuntimeError("The agent did not return a structured answer.")
    return structured_response.model_dump()
