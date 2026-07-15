"""
Testing type: Contract / schema testing (unit tests of the validation
logic itself — no chatbot call needed here).
"""
from contract_validation import answer_is_valid, question_is_valid


def test_normal_question_is_valid():
    ok, why = question_is_valid("What's the weather?")
    assert ok, why


def test_empty_question_is_invalid():
    ok, why = question_is_valid("")
    assert not ok


def test_oversized_question_is_invalid():
    ok, why = question_is_valid("a" * 501)
    assert not ok


def test_normal_answer_is_valid():
    ok, why = answer_is_valid("Here is a helpful answer.")
    assert ok, why


def test_empty_answer_is_invalid_by_default():
    ok, why = answer_is_valid("")
    assert not ok
