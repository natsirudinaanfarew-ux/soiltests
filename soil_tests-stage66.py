# === Stage 66: Система плагинов ===
# Project: SoilTests
"""
soil_plugins.py

A minimal, self-contained plugin system for the SoilTests project.
Provides a registry of extension functions and a simple dispatch
mechanism so that new analysis capabilities can be registered and
invoked without modifying existing modules.

Only the Python standard library is used.
"""

from __future__ import annotations

from typing import Callable, Dict, Hashable, Any


PluginFunction = Callable[..., Any]
PluginSpec = Callable[[Hashable], Callable[..., Any]]


class PluginRegistry:
    """Keeps track of registered extension functions.

    Each entry maps a descriptive name to a callable that receives the
    subject identifier (for example, a plot name or a sample id) and
    returns a function performing a specific analysis.
    """

    def __init__(self) -> None:
        self._plugins: Dict[Hashable, PluginFunction] = {}

    def register(self, name: Hashable, func: PluginFunction) -> None:
        """Register a new plugin function under the given name."""
        self._plugins[str(name)] = func

    def is_registered(self, name: Hashable) -> bool:
        """Return True when a plugin with the given name exists."""
        return str(name) in self._plugins

    def unregister(self, name: Hashable) -> bool:
        """Remove a plugin by name. Returns True if something was removed."""
        return self._plugins.pop(str(name), None) is not None

    def names(self) -> list:
        """Return the list of registered plugin names."""
        return sorted(self._plugins.keys())

    def dispatch(self, name: Hashable, subject: Any, *args: Any, **kwargs: Any) -> Any:
        """Look up and call the plugin identified by ``name``.

        The returned extension function receives ``subject`` as its first
        positional argument, followed by any additional ``args``/``kwargs``.
        Raises ``KeyError`` when no matching plugin is registered.
        """
        try:
            extension = self._plugins[str(name)]
        except KeyError as exc:
            raise KeyError(f"Unknown plugin: {name!r}") from exc
        return extension(subject, *args, **kwargs)


def make_registry() -> PluginRegistry:
    """Create a fresh, empty plugin registry."""
    return PluginRegistry()


def build_registry_with_defaults() -> PluginRegistry:
    """Create a registry pre-populated with a couple of sample plugins.

    These examples show how fertiliser recommendations could be attached
    to a plot or sample. They are intentionally tiny and self-contained.
    """
    registry = PluginRegistry()

    def recommend_fertiliser_for_plot(plot_name: str) -> dict:
        return {"plot": plot_name, "action": "add lime", "reason": "low pH"}

    def recommend_fertiliser_for_sample(sample_id: str) -> dict:
        return {"sample": sample_id, "action": "add nitrogen", "reason": "growth"}

    registry.register("recommend_fertiliser_for_plot", recommend_fertiliser_for_plot)
    registry.register("recommend_fertiliser_for_sample", recommend_fertiliser_for_sample)
    return registry
