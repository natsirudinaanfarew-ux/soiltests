# === Stage 56: Повторяющиеся напоминания ===
# Project: SoilTests
import datetime

def next_date(current, frequency):
    """Return the next reminder date for the given frequency.

    Frequencies: 'daily', 'weekly', 'monthly'.
    """
    if frequency == "daily":
        return current + datetime.timedelta(days=1)
    elif frequency == "weekly":
        return current + datetime.timedelta(weeks=1)
    elif frequency == "monthly":
        next_month = current.replace(day=min(current.day, 28)) + datetime.timedelta(days=30)
        return next_month
    else:
        raise ValueError("Unsupported frequency: " + str(frequency))

class Reminder:
    def __init__(self, message, frequency):
        self.message = message
        self.frequency = frequency
        self.next_date = None

    def schedule(self, current):
        """Set the next reminder date based on frequency."""
        self.next_date = next_date(current, self.frequency)

    def __str__(self):
        if self.next_date is None:
            return "Reminder: " + self.message + " (unscheduled)"
        return "Reminder: " + self.message + " -> " + self.next_date.strftime("%Y-%m-%d")
