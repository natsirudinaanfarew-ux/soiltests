# === Stage 46: Буфер журнала ===
# Project: SoilTests
from collections import deque


class SoilLogBuffer:
    """In-memory ring buffer of the most recent soil-test messages.

    Keeps only the last ``max_messages`` entries, discarding older ones.
    """

    def __init__(self, max_messages):
        self.max_messages = max(1, int(max_messages))
        self._buffer = deque(maxlen=self.max_messages)

    def add(self, message):
        self._buffer.append(message)

    def __len__(self):
        return len(self._buffer)

    def get(self, index=0):
        if index < 0 or index >= len(self):
            raise IndexError("message index out of range")
        return self._buffer[index]

    def peek(self):
        if not self._buffer:
            return None
        return self._buffer[-1]

    def snapshot(self):
        return list(self._buffer)
