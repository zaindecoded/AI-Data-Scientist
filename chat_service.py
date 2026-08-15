from __future__ import annotations

from typing import Any, Dict


class ChatService:
    def __init__(self):
        self.messages = []

    def send_message(self, message: str) -> Dict[str, Any]:
        reply = {"message": message, "reply": f"AI assistant received: {message}"}
        self.messages.append(reply)
        return reply
