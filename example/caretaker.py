from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from memento import Memento


@dataclass(slots=True)
class Caretaker:
    """
    Caretaker (Design Pattern Role)
    - Stores and manages Mementos (snapshots) without inspecting them.
    - Provides stack-based save/undo.
    """

    _stack: List[Memento] = field(default_factory=list)
    _labels: List[str] = field(default_factory=list)

    def save(self, memento: Memento, label: str = "") -> None:
        # Important: Caretaker never reads inside the Memento.
        self._stack.append(memento)
        self._labels.append(label)

    def can_undo(self) -> bool:
        return len(self._stack) > 0

    def undo(self) -> Optional[Memento]:
        if not self._stack:
            return None
        self._labels.pop()
        return self._stack.pop()

    def list_history(self) -> Tuple[str, ...]:
        # History strings are stored separately from Mementos.
        return tuple(self._labels)

    def get(self, index: int) -> Memento:
        # Returns a stored memento without inspecting it.
        return self._stack[index]

    def size(self) -> int:
        return len(self._stack)

