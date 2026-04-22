from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from caretaker import Caretaker
from originator import Originator


class GameSaveGUI:
    """
    GUI
    - Demonstrates the Memento pattern via a simple game "save/undo" interface.
    - Uses Originator to create/restore snapshots.
    - Uses Caretaker to store snapshots without inspecting them.
    """

    def __init__(self, root: tk.Tk, originator: Originator, caretaker: Caretaker) -> None:
        self._root = root
        self._originator = originator
        self._caretaker = caretaker

        self._root.title("Memento Pattern - Game Save System")

        self._player_name = tk.StringVar(value=self._originator.player_name)
        self._health = tk.StringVar(value=str(self._originator.health))
        self._pos_x = tk.StringVar(value=str(self._originator.position[0]))
        self._pos_y = tk.StringVar(value=str(self._originator.position[1]))
        self._inventory = tk.StringVar(value=", ".join(self._originator.inventory))

        self._build_layout()
        self._refresh_view()

    def _build_layout(self) -> None:
        self._root.columnconfigure(0, weight=1)
        self._root.rowconfigure(0, weight=1)

        outer = ttk.Frame(self._root, padding=12)
        outer.grid(row=0, column=0, sticky="nsew")
        outer.columnconfigure(0, weight=2)
        outer.columnconfigure(1, weight=3)
        outer.rowconfigure(2, weight=1)

        form = ttk.LabelFrame(outer, text="Player State (Originator)", padding=12)
        form.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Player name").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self._player_name).grid(row=0, column=1, sticky="ew", pady=2)

        ttk.Label(form, text="Health").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self._health).grid(row=1, column=1, sticky="ew", pady=2)

        pos = ttk.Frame(form)
        pos.grid(row=2, column=1, sticky="ew", pady=2)
        pos.columnconfigure(0, weight=1)
        pos.columnconfigure(1, weight=1)
        ttk.Label(form, text="Position (x, y)").grid(row=2, column=0, sticky="w", pady=2)
        ttk.Entry(pos, textvariable=self._pos_x, width=8).grid(row=0, column=0, sticky="ew", padx=(0, 6))
        ttk.Entry(pos, textvariable=self._pos_y, width=8).grid(row=0, column=1, sticky="ew")

        ttk.Label(form, text="Inventory (comma-separated)").grid(row=3, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self._inventory).grid(row=3, column=1, sticky="ew", pady=2)

        buttons = ttk.Frame(form)
        buttons.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        buttons.columnconfigure(0, weight=1)
        buttons.columnconfigure(1, weight=1)
        buttons.columnconfigure(2, weight=1)

        ttk.Button(buttons, text="Apply edits", command=self._apply_edits).grid(
            row=0, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(buttons, text="Save state", command=self._save_state).grid(
            row=0, column=1, sticky="ew", padx=(0, 6)
        )
        ttk.Button(buttons, text="Undo", command=self._undo).grid(row=0, column=2, sticky="ew")

        history = ttk.LabelFrame(outer, text="Save History (Caretaker stack)", padding=12)
        history.grid(row=0, column=1, rowspan=3, sticky="nsew")
        history.rowconfigure(0, weight=1)
        history.columnconfigure(0, weight=1)

        self._history_list = tk.Listbox(history, activestyle="none")
        self._history_list.grid(row=0, column=0, sticky="nsew")
        self._history_list.bind("<Double-Button-1>", self._restore_selected)

        scrollbar = ttk.Scrollbar(history, orient="vertical", command=self._history_list.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self._history_list.configure(yscrollcommand=scrollbar.set)

        ttk.Label(
            history,
            text="Tip: double-click a save to restore it (Caretaker returns a Memento; Originator restores).",
            wraplength=320,
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(8, 0))

        current = ttk.LabelFrame(outer, text="Current State (display)", padding=12)
        current.grid(row=1, column=0, sticky="nsew", padx=(0, 10), pady=(10, 0))
        current.columnconfigure(0, weight=1)
        self._current_text = tk.Text(current, height=6, width=48, state="disabled")
        self._current_text.grid(row=0, column=0, sticky="nsew")

        footer = ttk.Frame(outer)
        footer.grid(row=2, column=0, sticky="nsew", padx=(0, 10), pady=(10, 0))
        footer.columnconfigure(0, weight=1)
        self._status = ttk.Label(footer, text="")
        self._status.grid(row=0, column=0, sticky="w")

    def _parse_int(self, value: str, field_name: str) -> int:
        try:
            return int(value.strip())
        except ValueError:
            raise ValueError(f"{field_name} must be an integer.")

    def _apply_edits(self) -> None:
        try:
            health = self._parse_int(self._health.get(), "Health")
            x = self._parse_int(self._pos_x.get(), "Position x")
            y = self._parse_int(self._pos_y.get(), "Position y")
        except ValueError as e:
            messagebox.showerror("Invalid input", str(e))
            return

        name = self._player_name.get().strip() or "Player"
        inv = [s.strip() for s in self._inventory.get().split(",") if s.strip()]

        self._originator.player_name = name
        self._originator.health = health
        self._originator.position = (x, y)
        self._originator.inventory = inv
        self._refresh_view()

    def _save_state(self) -> None:
        # Snapshot is created by Originator; stored by Caretaker without inspection.
        mem = self._originator.createMemento()
        label = f"{self._caretaker.size():02d} - {self._originator.describe()}"
        self._caretaker.save(mem, label=label)
        self._refresh_history()
        self._set_status("Saved.")

    def _undo(self) -> None:
        mem = self._caretaker.undo()
        if mem is None:
            self._set_status("Nothing to undo.")
            return
        self._originator.restoreMemento(mem)
        self._sync_inputs_from_originator()
        self._refresh_history()
        self._refresh_view()
        self._set_status("Undone (restored last saved snapshot).")

    def _restore_selected(self, _event: object = None) -> None:
        selection = self._history_list.curselection()
        if not selection:
            return
        index = selection[0]
        try:
            mem = self._caretaker.get(index)
        except IndexError:
            return

        self._originator.restoreMemento(mem)
        self._sync_inputs_from_originator()
        self._refresh_view()
        self._set_status(f"Restored save #{index}.")

    def _sync_inputs_from_originator(self) -> None:
        self._player_name.set(self._originator.player_name)
        self._health.set(str(self._originator.health))
        self._pos_x.set(str(self._originator.position[0]))
        self._pos_y.set(str(self._originator.position[1]))
        self._inventory.set(", ".join(self._originator.inventory))

    def _refresh_view(self) -> None:
        x, y = self._originator.position
        state_text = (
            f"Player name: {self._originator.player_name}\n"
            f"Health: {self._originator.health}\n"
            f"Position: ({x}, {y})\n"
            f"Inventory: {', '.join(self._originator.inventory) if self._originator.inventory else '(empty)'}\n"
        )

        self._current_text.configure(state="normal")
        self._current_text.delete("1.0", "end")
        self._current_text.insert("1.0", state_text)
        self._current_text.configure(state="disabled")

        self._refresh_history()

    def _refresh_history(self) -> None:
        history = self._caretaker.list_history()
        self._history_list.delete(0, "end")
        for label in history:
            self._history_list.insert("end", label)

    def _set_status(self, msg: str) -> None:
        self._status.configure(text=msg)

