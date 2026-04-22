from __future__ import annotations

import tkinter as tk

from caretaker import Caretaker
from gui import GameSaveGUI
from originator import Originator


def main() -> None:
    originator = Originator(
        player_name="Alex",
        health=100,
        position=(0, 0),
        inventory=["potion", "sword"],
    )
    caretaker = Caretaker()

    root = tk.Tk()
    GameSaveGUI(root, originator=originator, caretaker=caretaker)
    root.mainloop()


if __name__ == "__main__":
    main()

