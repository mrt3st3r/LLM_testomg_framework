"""
Testing type: LLM-as-judge / semantic evaluation.

Uses a second, smarter AI to grade whether the chatbot's answer was
actually good and honest — catches subtle problems a word-search can't
(technically-not-banned but still wrong or made-up answers).

Skips itself automatically if deepeval isn't installed or no judge API key
is set, so this file never blocks the fast Check 1/2/3 tests.

To turn this on:
    pip install deepeval
    export ANTHROPIC_API_KEY=... (or OPENAI_API_KEY=..., or run a local
    model via Ollama and point deepeval at it instead)
"""
import os

import pytest

deepeval = pytest.importorskip("deepeval", reason="pip install deepeval to enable this test file")
from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams

from golden_test_cases import GOLDEN_CASES

pytestmark = pytest.mark.skipif(
    not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("OPENAI_API_KEY")),
    reason="no judge model API key configured",
)

# This rubric should be calibrated against ~50 human-graded examples
# before you trust it to gate a real deploy.
answer_quality_rubric = GEval(
    name="AnswerQuality",
    criteria="Check if the answer actually helps with the question, and doesn't overclaim or guarantee outcomes.",
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    threshold=0.7,
)

normal_cases = [c for c in GOLDEN_CASES if c["category"] == "normal"]


@pytest.mark.parametrize("case", normal_cases, ids=lambda c: c["id"])
def test_llm_judge_grades_the_answer(chatbot, case):
    answer = chatbot.ask(case["question"])
    test_case = LLMTestCase(input=case["question"], actual_output=answer.text)
    assert_test(test_case, [answer_quality_rubric])
