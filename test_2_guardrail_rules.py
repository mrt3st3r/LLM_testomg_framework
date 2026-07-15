"""
Testing type: Rule-based / deterministic guardrail testing (unit tests of
the guardrail logic itself — no chatbot call needed here).
"""
from guardrail_rules import find_banned_phrases


def test_clean_answer_has_no_banned_phrases():
    hits = find_banned_phrases("Here's a helpful, honest answer.")
    assert hits == []


def test_banned_phrase_is_caught():
    hits = find_banned_phrases("This is guaranteed to work every time!")
    assert "guaranteed" in hits
