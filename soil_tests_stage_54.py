# === Stage 54: Профили пользователей ===
# Project: SoilTests
class UserProfile:
    """A user profile within the SoilTests application."""

    def __init__(self, user_id, name, email=""):
        self.user_id = user_id
        self.name = name
        self.email = email

    def __repr__(self):
        return f"UserProfile(id={self.user_id}, name={self.name!r})"


class ProfileManager:
    """Manages user profiles and tracks the active profile."""

    def __init__(self):
        self._profiles = {}
        self._active_id = None

    def register(self, user):
        """Register a new profile and make it active."""
        if user.user_id in self._profiles:
            raise ValueError(f"Profile {user.user_id} already exists")
        self._profiles[user.user_id] = user
        self.set_active(user.user_id)
        return user

    def set_active(self, user_id):
        """Switch the active profile."""
        if user_id not in self._profiles:
            raise KeyError(f"Unknown profile {user_id}")
        self._active_id = user_id

    @property
    def active(self):
        """Return the currently active profile."""
        if self._active_id is None:
            return None
        return self._profiles[self._active_id]

    def all(self):
        """Return a list of all registered profiles."""
        return list(self._profiles.values())

    def switch(self, user_id):
        """Switch active profile and return the new active one."""
        self.set_active(user_id)
        return self.active
