from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple


@dataclass(frozen=True, slots=True)
class Memento:
    """
    Memento (Design Pattern Role)
    - Stores an immutable snapshot of Originator state.
    - Intentionally opaque to external code (Caretaker must not inspect it).

    In Python, "privacy" is by convention. This class makes state difficult to
    access accidentally by using name-mangling and no public getters.
    Only the Originator is expected to read/write the snapshot.
    """

    __state: Dict[str, Any]

    @staticmethod
    def _create(
        *,
        player_name: str,
        health: int,
        position: Tuple[int, int],
        inventory: Tuple[str, ...],
    ) -> "Memento":
        # Internal constructor used by Originator to build a snapshot.
        return Memento(
            {
                "player_name": player_name,
                "health": int(health),
                "position": (int(position[0]), int(position[1])),
                "inventory": tuple(inventory),
            }
        )

