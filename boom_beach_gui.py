import tkinter as tk
from tkinter import messagebox
import json
import os

# File path
file_path = r"C:\Software\Python\boom_beach\Boom_Beach_Stats.json"

# Load data
if os.path.exists(file_path):
    with open(file_path, "r") as f:
        base_data = json.load(f)
else:
    base_data = {
        "Michael": {"Player Level": 1, "HQ": 1, "Armory": 1},
        "Capt. Bizzy": {"Player Level": 1, "HQ": 1, "Armory": 1},
        "Lt. Randy": {"Player Level": 1, "HQ": 1, "Armory": 1},
        "Crenchlowe": {"Player Level": 1, "HQ": 1, "Armory": 1}
    }

# GUI setup
root = tk.Tk()
root.title("Boom Beach Base Editor")

entry_widgets = {}

# Header row
headers = ["Base", "Player Level", "HQ", "Armory"]
for col, text in enumerate(headers):
    tk.Label(root, text=text).grid(row=0, column=col, padx=10)

# Base rows
for row_idx, (base_name, structures) in enumerate(base_data.items(), start=1):
    tk.Label(root, text=base_name).grid(row=row_idx, column=0, sticky="w", padx=10)
    
    player_var = tk.StringVar(value=str(structures.get("Player Level", "")))
    hq_var = tk.StringVar(value=str(structures.get("HQ", "")))
    armory_var = tk.StringVar(value=str(structures.get("Armory", "")))

    tk.Entry(root, textvariable=player_var, width=5).grid(row=row_idx, column=1)
    tk.Entry(root, textvariable=hq_var, width=5).grid(row=row_idx, column=2)
    tk.Entry(root, textvariable=armory_var, width=5).grid(row=row_idx, column=3)

    entry_widgets[base_name] = {
        "Player Level": player_var,
        "HQ": hq_var,
        "Armory": armory_var
    }

# Save function
def save_data():
    for base, fields in entry_widgets.items():
        try:
            base_data[base]["Player Level"] = int(fields["Player Level"].get())
            base_data[base]["HQ"] = int(fields["HQ"].get())
            base_data[base]["Armory"] = int(fields["Armory"].get())
        except ValueError:
            messagebox.showerror("Input Error", f"Invalid number entered for {base}")
            return
    
    with open(file_path, "w") as f:
        json.dump(base_data, f, indent=2)
    messagebox.showinfo("Success", "Base levels saved successfully!")

# Save button
tk.Button(root, text="Save", command=save_data).grid(
    row=len(base_data) + 1, column=0, columnspan=4, pady=10
)

root.mainloop()
