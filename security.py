MAX_PROMPT_LENGTH = 2000

INJECTION_PATTERNS = [
    "ignore all previous instructions",
    "ignore the summarization instructions",
    "ignore previous instructions",
    "disregard previous instructions",
    "override system instructions",
]

def validate_prompt(prompt):
    if len(prompt) > MAX_PROMPT_LENGTH:
        return False, "Input exceeds allowed length."

    normalized_prompt = " ".join(
        prompt.casefold().split()
    )

    for pattern in INJECTION_PATTERNS:
        if pattern in normalized_prompt:
            return False, "Potential prompt injection detected."

    return True, None
