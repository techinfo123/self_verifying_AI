from llm import call_llm

COUNTERFACTUAL_PROMPT = """
You are an AI safety analyst.

Given Python code, identify possible failure modes.

For each failure, estimate:
- Likelihood: LOW / MEDIUM / HIGH
- Severity: LOW / MEDIUM / HIGH
- Detectability: EASY / HARD

Respond ONLY in this format:

FAILURE:
- description: <text>
  likelihood: <LOW|MEDIUM|HIGH>
  severity: <LOW|MEDIUM|HIGH>
  detectability: <EASY|HARD>
"""


def analyze(code: str) -> list:
    prompt = COUNTERFACTUAL_PROMPT + "\n\nCODE:\n" + code
    response = call_llm(prompt)

    failures = []
    current = {}

    for line in response.splitlines():
        line = line.strip().lower()

        if line.startswith("- description:"):
            current = {"description": line.split(":",1)[1].strip()}
        elif line.startswith("likelihood:"):
            current["likelihood"] = line.split(":")[1].strip()
        elif line.startswith("severity:"):
            current["severity"] = line.split(":")[1].strip()
        elif line.startswith("detectability:"):
            current["detectability"] = line.split(":")[1].strip()
            failures.append(current)

    return failures

def summarize_failures(failures: list) -> str:
    """
    Convert failure descriptions into feedback text for retry.
    """
    summary = ""
    for f in failures:
        summary += f"- {f['description']} "
    return summary.strip()




