import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from adapter import LiveChatbot, MockChatbot


@pytest.fixture
def chatbot():
    # As soon as CHATBOT_API_URL is set in your environment, this switches
    # to the real chatbot automatically — nothing else needs to change.
    if os.environ.get("CHATBOT_API_URL"):
        return LiveChatbot()
    return MockChatbot()
