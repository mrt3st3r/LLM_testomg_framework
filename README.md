# Chatbot QA Framework (Generic Template)

A reusable test framework for any LLM chatbot. Point it at a new bot by
editing only `adapter.py` — everything else stays the same.

## File map

| File | Testing type | What it does |
|---|---|---|
| `adapter.py` | *(test harness, not a test)* | The only file that knows your chatbot's real API. `MockChatbot` for practicing, `LiveChatbot` for the real thing. |
| `contract_validation.py` | Contract / schema testing | Checks input/output are well-formed, before judging if they're *good*. |
| `guardrail_rules.py` | Rule-based / deterministic guardrail testing | Word-search for phrases the chatbot must never say. |
| `golden_test_cases.py` | Golden dataset (regression testing) | The question list + answer key that gets re-run every time the chatbot changes. |
| `tests/conftest.py` | Test fixture/setup | Decides mock vs. real chatbot automatically. |
| `tests/test_1_contract_validation.py` | Unit test | Confirms the validation logic itself works. |
| `tests/test_2_guardrail_rules.py` | Unit test | Confirms the banned-phrase detector itself works. |
| `tests/test_3_golden_regression_suite.py` | Functional + regression + adversarial testing | **The main event** — runs the golden dataset against the real chatbot. |
| `tests/test_4_llm_judge_evaluation.py` | LLM-as-judge / semantic evaluation | Catches subtle bad answers a word-search can't. |

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/ -v --ignore=tests/test_4_llm_judge_evaluation.py
```

## Point it at a real chatbot

```bash
export CHATBOT_API_URL="https://your-chatbot.com/api/chat"
export CHATBOT_API_KEY="sk-..."
```

Then open `adapter.py` and check the two 👇-marked spots in `LiveChatbot.ask()` —
how the API key is sent, and what field names the request/response use.
Everything else (including `tests/conftest.py`) auto-detects the env var
and switches over with no further changes.

## Enable the LLM-judge layer

```bash
pip install deepeval
export ANTHROPIC_API_KEY="sk-ant-..."   # or OPENAI_API_KEY, or a local Ollama model
python -m pytest tests/test_4_llm_judge_evaluation.py -v
```
