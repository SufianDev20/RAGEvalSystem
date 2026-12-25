from deepeval.metrics import ContextualRelevancyMetric
from deepeval.test_case import LLMTestCase

test_case = LLMTestCase(
    input="Where do penguins live",
    actual_output="Penguins live in the Southern Hemisphere, including the icy coasts of Antarctica, the cool shores of South America and southern Africa, and even the Galapagos Islands near the equator.",
    expected_output=[
        "Penguins use their flippers like paddles, while their feet and tails help them steer."
    ],
)
metric = ContextualRelevancyMetric(threshold=0.7)

metric.measure(test_case)
print("Score", metric.score)
print("Reason", metric.reason)
