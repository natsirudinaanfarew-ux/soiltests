# === Stage 55: Роли доступа ===
# Project: SoilTests
# Stage 55: Simple roles (reader, editor) and permission checks before mutation.
# Standalone module: self-contained imports and helper definitions, stdlib only.


class Role:
    """A permission role that can grant read-only or read-write access."""

    def __init__(self, name, is_editor):
        self.name = name
        self.is_editor = is_editor

    def can_edit(self):
        return self.is_editor


class AccessDenied(Exception):
    """Raised when an operation is not permitted for the current role."""


class SoilContext:
    """Holds a simple access model and validates mutations against it."""

    def __init__(self):
        self._current_role = None

    def set_role(self, role):
        self._current_role = role

    def current_role(self):
        return self._current_role

    def require_read(self):
        return self._current_role is not None

    def require_edit(self):
        if self._current_role is None:
            raise AccessDenied("No role assigned.")
        if not self._current_role.can_edit():
            raise AccessDenied("Reader cannot modify soil data.")

    def is_allowed(self, operation):
        if operation == "read":
            return self.require_read()
        if operation == "edit":
            return self.require_edit()
        return False


def guard_edit(context, operation="edit"):
    """Convenience wrapper around the context permission checks."""
    if context.is_allowed(operation):
        return True
    raise AccessDenied("Permission denied for '{}'.".format(operation))


def assign_role(context, name, is_editor):
    """Assign a role to the context and return the active role."""
    role = Role(name, is_editor)
    context.set_role(role)
    return role


def main():
    ctx = SoilContext()
    assign_role(ctx, "reader", is_editor=False)

    if guard_edit(ctx, "read"):
        print("Reader may read soil data.")

    try:
        guard_edit(ctx, "edit")
    except AccessDenied as err:
        print("Reader blocked from editing:", err)

    assign_role(ctx, "editor", is_editor=True)

    if guard_edit(ctx, "edit"):
        print("Editor may modify soil data.")


if __name__ == "__main__":
    main()
