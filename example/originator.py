from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple

from memento import Memento


@dataclass(slots=True)
class Originator:
    """
    Originator (Design Pattern Role)
    - Holds the current "game state".
    - Creates Mementos (snapshots) of itself.
    - Restores its state from a Memento.
    """

    player_name: str = "Player"
    health: int = 100
    position: Tuple[int, int] = (0, 0)
    inventory: List[str] = field(default_factory=list)

    def createMemento(self) -> Memento:
        # Snapshot is immutable and copies mutable fields (inventory).
        return Memento._create(
            player_name=self.player_name,
            health=self.health,
            position=self.position,
            inventory=tuple(self.inventory),
        )

    def restoreMemento(self, memento: Memento) -> None:
        # Only the Originator reads from the Memento (Caretaker must not).
        state = memento._Memento__state  # type: ignore[attr-defined]

        self.player_name = str(state["player_name"])
        self.health = int(state["health"])
        self.position = (int(state["position"][0]), int(state["position"][1]))
        self.inventory = list(state["inventory"])

    def describe(self) -> str:
        # Convenience for the GUI history list (not part of the pattern).
        x, y = self.position
        return f"{self.player_name} | HP {self.health} | ({x},{y}) | {len(self.inventory)} items"

