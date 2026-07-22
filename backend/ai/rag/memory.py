from collections import deque


class ConversationMemory:
    def __init__(self, max_turns: int = 5):
        self.history = deque(maxlen=max_turns)

    def add(self, question: str, answer: str):
        self.history.append({
            "question": question,
            "answer": answer
        })

    def get_history(self):
        return list(self.history)

    def clear(self):
        self.history.clear()