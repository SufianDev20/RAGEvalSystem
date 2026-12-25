from pydantic import BaseModel, Field


# It will return {"answer":"haja","context":"confrefsaa"}
class Answer(BaseModel):
    answer: str = Field(description="The answer that is needed for the user question")
    context: str = Field(
        description="This is the context that the agent used to replay to the user question"
    )
