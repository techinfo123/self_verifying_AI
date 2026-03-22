from generator import generate
from counterfactual import analyze
from risk import estimate_risk
from policy import decide

task = "Write a Python function to add two numbers."

code = generate(task)

print("\n--- GENERATED CODE ---\n")
print(code)

failures = analyze(code)

print("\n--- COUNTERFACTUAL FAILURES ---")
for f in failures:
    print("-", f)

risk = estimate_risk(failures)
decision = decide(risk)

print("\n--- DECISION ---")
print("Risk Score:", risk)
print("Decision:", decision)
