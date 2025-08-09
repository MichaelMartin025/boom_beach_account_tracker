import json
import os, sys
from copy import deepcopy
from datetime import datetime
import tkinter as tk
from tkinter import messagebox
import subprocess


# ----------------------------------------------------------------------
# CONFIGURATION – adjust these paths & starting values if you like
# ----------------------------------------------------------------------
SAVE_DIR = r"C:\Software\Python\boom_beach"        # directory for both files
STATE_FILE   = os.path.join(SAVE_DIR, "Boom_Beach_Stats.json")
HISTORY_FILE = os.path.join(SAVE_DIR, "Boom_Beach_History.json")

BASE_IDS = ["Michael", "Capt. Bizzy", "Lt. Randy", "Crenchlowe"]
DEFAULT_STRUCTURE = {"Player Level": 1, "HQ": 1, "Armory": 1, "Number of Landing Craft": 1}
# ----------------------------------------------------------------------

# Ensure the save directory exists
os.makedirs(SAVE_DIR, exist_ok=True)

# ----------------------------------------------------------------------
# Load previous state (or create a fresh one)
# ----------------------------------------------------------------------
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as f:
        base_data: dict[str, dict[str, int]] = json.load(f)
else:
    base_data = {bid: deepcopy(DEFAULT_STRUCTURE) for bid in BASE_IDS}

# ----------------------------------------------------------------------
# --------------------------  GUI SECTION  -----------------------------
# ----------------------------------------------------------------------
root = tk.Tk()
root.title("Boom Beach Base Editor")

# Keep Entry widgets in a nested dict for easy retrieval
entry_widgets: dict[str, dict[str, tk.StringVar]] = {}

# Header row
headers = ["Base", "Player Level", "HQ", "Armory", "# Landing Craft"]
for col, hdr in enumerate(headers):
    tk.Label(root, text=hdr, font=("Segoe UI", 9, "bold")).grid(
        row=0, column=col, padx=8, pady=4
    )

# One row per base
for row, (base_name, structures) in enumerate(base_data.items(), start=1):
    tk.Label(root, text=base_name).grid(row=row, column=0, sticky="w", padx=8)

    # Create text variables seeded with current values
    player_var = tk.StringVar(value=str(structures.get("Player Level", "")))
    hq_var     = tk.StringVar(value=str(structures.get("HQ",          "")))
    arm_var    = tk.StringVar(value=str(structures.get("Armory",      "")))
    land_var   = tk.StringVar(value=str(structures.get("Number of Landing Craft", "")))

    # Entry boxes
    tk.Entry(root, textvariable=player_var, width=6, justify="center").grid(row=row, column=1)
    tk.Entry(root, textvariable=hq_var,     width=6, justify="center").grid(row=row, column=2)
    tk.Entry(root, textvariable=arm_var,    width=6, justify="center").grid(row=row, column=3)
    tk.Entry(root, textvariable=land_var,   width=6, justify="center").grid(row=row, column=4)

    # Stash variables so we can read them later
    entry_widgets[base_name] = {
        "Player Level": player_var,
        "HQ": hq_var,
        "Armory": arm_var,
        "Number of Landing Craft": land_var
    }


def open_landing_craft_gui():
    try:
        exe_path = os.path.join(os.path.dirname(sys.argv[0]), "landing_craft_gui.exe")
        subprocess.Popen([exe_path])
    except FileNotFoundError:
        messagebox.showerror("Error", "Could not open Landing Craft GUI. Is the file path correct?")


# ----------------------------------------------------------------------
# SAVE BUTTON CALLBACK
# ----------------------------------------------------------------------
def save_data() -> None:
    """Validate input, update current state, and log a snapshot."""
    # 1️⃣  pull values out of the entry boxes
    for base, vars_ in entry_widgets.items():
        try:
            base_data[base]["Player Level"] = int(vars_["Player Level"].get())
            base_data[base]["HQ"]           = int(vars_["HQ"].get())
            base_data[base]["Armory"]       = int(vars_["Armory"].get())
            base_data[base]["Number of Landing Craft"] = int(vars_["Number of Landing Craft"].get())
        except ValueError:
            messagebox.showerror("Input error", f"Non-numeric level for '{base}'.")
            return

    # 2️⃣  write the *current* state file
    with open(STATE_FILE, "w") as f_state:
        json.dump(base_data, f_state, indent=2)

    # 3️⃣  append a timestamped snapshot to the history file
    snapshot = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        **deepcopy(base_data),       # deep copy so history is immutable
    }

    history: list[dict] = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f_hist:
            history = json.load(f_hist)

    history.append(snapshot)

    with open(HISTORY_FILE, "w") as f_hist:
        json.dump(history, f_hist, indent=2)

    # 4️⃣  tell the user we’re done
    messagebox.showinfo("Saved", "Levels updated and snapshot logged!")

# Save button
tk.Button(root, text="Save", command=save_data, width=8).grid(
    row=len(base_data) + 1,
    column=0,
    columnspan=5,
    pady=10,)

# Open Landing Craft GUI
tk.Button(root, text="View Landing Craft", command=open_landing_craft_gui, width=16).grid(
    row=len(base_data) + 2, column=0, columnspan=5, pady=(0, 10)

)






root.mainloop()
