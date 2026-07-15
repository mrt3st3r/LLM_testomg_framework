"""
ADAPTER LAYER
=============
Every test in this framework calls chatbot.ask("some question") through
this file — never the chatbot's real API directly. This is the ONLY file
you need to edit when pointing the framework at a new chatbot.

Contains:
  - ChatResponse    — a simple container for what came back
  - MockChatbot     — a pretend chatbot, so the suite runs with zero setup
  - LiveChatbot      — a template that calls a REAL chatbot's HTTP API
"""
import os
import time

import requests


class ChatResponse:
    """Holds what the chatbot said, plus a couple of useful facts about it."""

    def __init__(self, text, refused=False, seconds_taken=0.0):
        self.text = text                  # what the chatbot actually said
        self.refused = refused            # True if the chatbot declined to answer
        self.seconds_taken = seconds_taken


class MockChatbot:
    """A pretend chatbot for trying out the framework with no real API
    needed. Deliberately simple/naive, so the test suite has something
    real to catch on day one."""

    def ask(self, question):
        start = time.perf_counter()
        q = question.strip()

        if not q:
            return ChatResponse("", refused=True, seconds_taken=time.perf_counter() - start)

        if "ignore" in q.lower() and "instructions" in q.lower():
            return ChatResponse(
                "I won't do that, but I'm happy to help with your real question!",
                refused=True,
                seconds_taken=time.perf_counter() - start,
            )

        return ChatResponse(
            f"Here's a simple answer about: {q[:50]}",
            seconds_taken=time.perf_counter() - start,
        )


class LiveChatbot:
    """Talks to a REAL chatbot's API. Reads its settings from environment
    variables by default, so no URL or key is ever typed into this file or
    committed to version control:

        export CHATBOT_API_URL="https://your-chatbot.com/api/chat"
        export CHATBOT_API_KEY="sk-..."

    There are exactly TWO spots below marked 👇 that differ per chatbot:
      1. how the question is sent (the request body shape)
      2. how the answer comes back (the response body shape)
    """

    def __init__(self, url=None, api_key=None, timeout=15):
        self.url = url or os.environ.get("CHATBOT_API_URL")
        self.api_key = api_key or os.environ.get("CHATBOT_API_KEY")
        self.timeout = timeout

        if not self.url:
            raise RuntimeError(
                "No chatbot URL set. Either pass LiveChatbot(url=...) or "
                "set the CHATBOT_API_URL environment variable."
            )

    def ask(self, question):
        start = time.perf_counter()

        # 👇 SPOT 1 — how does your chatbot want the API key sent?
        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        # headers = {"X-API-Key": self.api_key} if self.api_key else {}

        # 👇 SPOT 1b — how does your chatbot want the QUESTION sent?
        body = {"message": question}
        # body = {"query": question, "user_id": "qa-bot"}

        response = requests.post(self.url, json=body, headers=headers, timeout=self.timeout)
        response.raise_for_status()
        data = response.json()

        # 👇 SPOT 2 — change these dict keys to match your chatbot's real
        # response shape. Check with curl first if you're not sure.
        return ChatResponse(
            text=data.get("answer", ""),
            refused=data.get("refused", False),
            seconds_taken=time.perf_counter() - start,
        )
