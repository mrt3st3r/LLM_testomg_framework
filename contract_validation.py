"""
CONTRACT VALIDATION
====================
Testing type: Contract / schema testing.

Checks the SHAPE of a question/answer is valid — not whether the content
is good, just whether it's well-formed. Runs in milliseconds, no chatbot
call needed for the input checks. This is the cheapest, fastest layer —
it should run on every single change.
"""


def question_is_valid(question: str) -> tuple[bool, str]:
    """Returns (True, "") if the question is well-formed enough to send,
    or (False, "why not") if it should be rejected before it ever reaches
    the chatbot."""
    if not question or not question.strip():
        return False, "question is empty"
    if len(question) > 500:
        return False, "question is too long"
    return True, ""


def answer_is_valid(answer_text: str, allow_empty: bool = False) -> tuple[bool, str]:
    """Returns (True, "") if the chatbot's answer is a properly-shaped
    response — NOT a judgment on whether it's a GOOD answer, just a real one."""
    if not allow_empty and not answer_text.strip():
        return False, "answer was empty"
    if len(answer_text) > 5000:
        return False, "answer was suspiciously huge"
    return True, ""
