from llm import call_llm

SYSTEM_PROMPT = """
You are a careful programming assistant.

Rules:
- Output ONLY valid code
- No markdown
- No explanations
- Use correct syntax for the requested language
"""

def generate(task: str, language: str, feedback: str = None) -> str:
    prompt = SYSTEM_PROMPT
    prompt += f"\nTarget language: {language}\n"
    prompt += f"Task:\n{task}\n"

    if feedback:
        prompt += (
            "\nIMPORTANT:\n"
            "The previous solution had the following problems:\n"
            f"{feedback}\n\n"
            "You MUST modify the code to explicitly fix these issues.\n"
            "Do NOT repeat the previous solution.\n"
        )

    return call_llm(prompt)


