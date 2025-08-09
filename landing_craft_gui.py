import tkinter as tk
from tkinter import messagebox
import json
import os

# -------------------------------------------------------
# File and data setup
# -------------------------------------------------------
SAVE_DIR = r"C:\Software\Python\boom_beach"
FILE_PATH = os.path.join(SAVE_DIR, "Landing_Craft_Levels.json")

BASE_IDS = ["Michael", "Capt. Bizzy", "Lt. Randy", "Crenchlowe"]
MAX_CRAFT = 8

# Ensure folder exists
os.makedirs(SAVE_DIR, exist_ok=True)

# Load or initialize craft level data
if os.path.exists(FILE_PATH):
    with open(FILE_PATH, "r") as f:
        craft_data: dict[str, list[int]] = json.load(f)
else:
    craft_data = {bid: [] for bid in BASE_IDS}  # no crafts by default

# -------------------------------------------------------
# GUI Setup
# -------------------------------------------------------
root = tk.Tk()
root.title("Landing Craft Levels")

entry_widgets: dict[str, list[tk.StringVar]] = {}

# Header
tk.Label(root, text="Base", font=("Segoe UI", 9, "bold")).grid(row=0, column=0, padx=8, pady=5)

for i in range(MAX_CRAFT):
    tk.Label(root, text=f"Craft {i+1}", font=("Segoe UI", 9, "bold")).grid(row=0, column=i+1, padx=5)

# Base rows
for row, base_name in enumerate(BASE_IDS, start=1):
    tk.Label(root, text=base_name).grid(row=row, column=0, sticky="w", padx=8)

    base_vars = []
    levels = craft_data.get(base_name, [])
    for i in range(MAX_CRAFT):
        level = levels[i] if i < len(levels) else ""
        var = tk.StringVar(value=str(level))

        entry = tk.Entry(root, textvariable=var, width=5, justify="center")

        if str(level).strip() == "":
            entry.configure(background="#e6e6e6")  # light gray background

        entry.grid(row=row, column=i + 1)
        base_vars.append(var)

    entry_widgets[base_name] = base_vars

# -------------------------------------------------------
# Save function
# -------------------------------------------------------
def save_craft_levels():
    new_data = {}
    for base, vars_ in entry_widgets.items():
        levels = []
        for var in vars_:
            val = var.get().strip()
            if val == "":
                continue  # empty = craft not unlocked yet
            try:
                levels.append(int(val))
            except ValueError:
                messagebox.showerror("Input error", f"Invalid number for {base}")
                return
        new_data[base] = levels

    with open(FILE_PATH, "w") as f:
        json.dump(new_data, f, indent=2)
    
    messagebox.showinfo("Saved", "Landing craft levels updated.")

# Save button
tk.Button(root, text="Save", command=save_craft_levels, width=10).grid(
    row=len(BASE_IDS)+1, column=0, columnspan=MAX_CRAFT+1, pady=10
)

root.mainloop()
