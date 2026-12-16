# === Stage 51: Отмена и повтор ===
# Project: SoilTests
class OperationStack:
    def __init__(self):
        self._stack = []

    def push(self, operation):
        self._stack.append(operation)

    def pop(self):
        if not self._stack:
            return None
        return self._stack.pop()

    def is_empty(self):
        return len(self._stack) == 0

    def size(self):
        return len(self._stack)


class UndoManager:
    def __init__(self):
        self._operations = OperationStack()

    def record(self, operation):
        self._operations.push(operation)

    def undo(self):
        operation = self._operations.pop()
        if operation is not None:
            operation.undo()
        return operation

    def can_undo(self):
        return not self._operations.is_empty()

    def redo(self):
        operation = self._operations.pop()
        if operation is not None:
            operation.redo()
            self._operations.push(operation)
        return operation

    def can_redo(self):
        return not self._operations.is_empty()


class SoilOperation:
    def __init__(self, description):
        self._description = description

    def undo(self):
        raise NotImplementedError

    def redo(self):
        raise NotImplementedError


class AddSampleOperation(SoilOperation):
    def __init__(self, sample, sample_id, plot):
        super().__init__("add_sample")
        self._sample = sample
        self._sample_id = sample_id
        self._plot = plot
        self._is_undone = False

    def undo(self):
        if not self._is_undone:
            self._plot.remove_sample(self._sample_id)
            self._sample = None
            self._is_undone = True

    def redo(self):
        if self._is_undone:
            self._plot.add_sample(self._sample_id, self._sample)
            self._is_undone = False


class UpdateSoilOperation(SoilOperation):
    def __init__(self, plot, field, old_value, new_value):
        super().__init__("update_soil")
        self._plot = plot
        self._field = field
        self._old_value = old_value
        self._new_value = new_value
        self._is_undone = False

    def undo(self):
        if not self._is_undone:
            setattr(self._plot, self._field, self._old_value)
            self._is_undone = True

    def redo(self):
        if self._is_undone:
            setattr(self._plot, self._field, self._new_value)
            self._is_undone = False
