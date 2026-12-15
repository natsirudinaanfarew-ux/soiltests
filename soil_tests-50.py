# === Stage 50: Алиасы команд ===
# Project: SoilTests
from collections import OrderedDict


class CommandRegistry:
    """Registry mapping short command aliases to handler functions."""

    def __init__(self):
        self._commands = OrderedDict()

    def register(self, alias, handler):
        self._commands[alias] = handler

    def get(self, alias):
        return self._commands.get(alias)

    def has(self, alias):
        return alias in self._commands

    def aliases(self):
        return list(self._commands.keys())


class UserAbbreviations:
    """Maps user-typed abbreviations to full field values."""

    def __init__(self):
        self._map = OrderedDict()

    def add(self, abbreviation, full_value):
        self._map[abbreviation] = full_value

    def resolve(self, token):
        for abbreviation, full_value in self._map.items():
            if token == abbreviation or token.startswith(abbreviation + ":"):
                return full_value
        return None

    def contains(self, abbreviation):
        return abbreviation in self._map
