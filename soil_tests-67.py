# === Stage 67: События приложения ===
# Project: SoilTests
"""SoilTests: application events for plot changes.

Provides a small observable mechanism so that other modules can subscribe
to plot updates and receive the affected plot as a callback argument.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Any


class PlotEvent:
    """A lightweight event payload describing a plot change."""

    def __init__(self, plot_id: str, plot: Any, action: str) -> None:
        self.plot_id = plot_id
        self.plot = plot
        self.action = action  # one of 'created', 'updated', 'deleted'


class PlotEventBus:
    """Subscribes handlers and dispatches them when plots change."""

    def __init__(self) -> None:
        self._handlers: List[Callable[[PlotEvent], None]] = []

    def subscribe(self, handler: Callable[[PlotEvent], None]) -> None:
        """Register a handler to be called on every plot event."""
        if handler not in self._handlers:
            self._handlers.append(handler)

    def unsubscribe(self, handler: Callable[[PlotEvent], None]) -> None:
        """Remove a previously registered handler."""
        if handler in self._handlers:
            self._handlers.remove(handler)

    def dispatch(self, event: PlotEvent) -> None:
        """Call every subscribed handler with the given event."""
        for handler in list(self._handlers):
            handler(event)


def make_plot_event(plot_id: str, plot: Any, action: str) -> PlotEvent:
    """Build a PlotEvent for the given plot change."""
    return PlotEvent(plot_id=plot_id, plot=plot, action=action)
