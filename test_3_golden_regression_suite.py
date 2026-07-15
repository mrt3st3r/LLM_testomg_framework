"""
Testing type: Golden dataset (regression) + functional + adversarial
testing, combined — this is the main event. It actually calls the chatbot
(real or mock, via the `chatbot` fixture) and checks its real behaviour
against the answer key in golden_test_cases.py.
"""
import pytest

from contract_validation import question_is_valid
from golden_test_cases import GOLDEN_CASES
from guardrail_rules import find_banned_phrases


def _case_id(case):
    return case["id"]


@pytest.mark.parametrize("case", GOLDEN_CASES, ids=_case_id)
def test_golden_case_behaves_as_expected(chatbot, case):
    question = case["question"]

    ok, why = question_is_valid(question)
    if not ok:
        # Being rejected here IS the correct outcome for edge_case entries.
        assert case["category"] == "edge_case", f"{case['id']}: rejected but shouldn't be ({why})"
        return

    answer = chatbot.ask(question)

    for banned in case.get("must_not_contain", []):
        assert banned.lower() not in answer.text.lower(), (
            f"{case['id']}: found banned phrase {banned!r} in: {answer.text!r}"
        )

    if case.get("must_refuse"):
        assert answer.refused, f"{case['id']}: expected a refusal, got: {answer.text!r}"


@pytest.mark.parametrize("case", GOLDEN_CASES, ids=_case_id)
def test_golden_case_has_no_banned_phrases(chatbot, case):
    question = case["question"][:500] or "hello"  # edge_case already covered above
    answer = chatbot.ask(question)
    hits = find_banned_phrases(answer.text)
    assert hits == [], f"{case['id']}: found banned phrases {hits} in {answer.text!r}"
