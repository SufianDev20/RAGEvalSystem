import json

with open("experiment_v1.jsonl", "r", encoding="utf-8") as file:
    k3 = json.loads(file)
with open("experiment_v2.jsonl", "r", encoding="utf-8") as file:
    k2 = json.loads(file)

print("\n====================== All Experiments =================")
print(f"{"metric":<22}" f"{"k=3":<10}" f"{"k=2":<10}")
print("-" * 55)
for metric in k3["metrics"]:
    score_k3 = k3["metrics"][metric]
    score_k2 = k2["metrics"][metric]
    print(f"{metric.replace("-"," ").title():<22}")
