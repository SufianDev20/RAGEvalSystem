import os

from dotenv import load_dotenv
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.models import OpenRouterModel
from deepeval.test_case import LLMTestCase

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENROUTER_API_KEY is not configured. Add it to .env or your environment."
    )

judge_model = OpenRouterModel(
    model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
    api_key=api_key,
    temperature=0.0,
    generation_kwargs={"max_tokens": 2048},
)

test_case = LLMTestCase(
    input="What do penguins eat?",
    actual_output=(
        "Penguins primarily feed on marine animals such as krill and tiny fish."
    ),
)
metric = AnswerRelevancyMetric(
    threshold=0.7,
    model=judge_model,
)  # Means if greater than 0.7 True else False

metric.measure(test_case)
print("Score:", metric.score)
print("Reason:", metric.reason)
print("Passed:", metric.is_successful())
