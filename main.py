import customtkinter as ctk
from tkinter import filedialog
import json
import os
from scanner import count_files

# -----------------------------
# App Appearance
# -----------------------------
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Settings
# -----------------------------
SETTINGS_FILE = "settings.json"
selected_folder = ""

# -----------------------------
# Functions
# -----------------------------
def save_settings():
    """Save the selected Mods folder."""

    settings = {
        "mods_folder": selected_folder
    }

    with open(SETTINGS_FILE, "w") as file:
        json.dump(settings, file)


def load_settings():
    """Load the saved Mods folder."""

    global selected_folder

    if os.path.exists(SETTINGS_FILE):

        with open(SETTINGS_FILE, "r") as file:

            settings = json.load(file)

        selected_folder = settings.get("mods_folder", "")

        if selected_folder:
            folder_label.configure(
                text=f"Selected Folder:\n{selected_folder}"
            )

            status.configure(
                text="✅ Mods folder loaded!"
            )


def browse_folder():
    """Browse for the Sims 4 Mods folder."""

    global selected_folder

    folder = filedialog.askdirectory(
        title="Select your Sims 4 Mods Folder"
    )

    if folder:

        selected_folder = folder

        save_settings()

        folder_label.configure(
            text=f"Selected Folder:\n{selected_folder}"
        )

        status.configure(
            text="✅ Mods folder selected!"
        )

def start_scan():

    if not selected_folder:

        status.configure(
            text="⚠ Please choose a Mods folder first."
        )

        return

    total = count_files(selected_folder)

    status.configure(
        text=f"✅ Found {total:,} files!"
    )
# -----------------------------
# Create Window
# -----------------------------
app = ctk.CTk()

app.title("🩺 ModMedic")
app.geometry("700x500")

# -----------------------------
# Title
# -----------------------------
title = ctk.CTkLabel(
    app,
    text="🩺 ModMedic",
    font=("Arial", 30, "bold")
)
title.pack(pady=20)

subtitle = ctk.CTkLabel(
    app,
    text="Keeping your Sims 4 Mods healthy.",
    font=("Arial", 16)
)
subtitle.pack()

# -----------------------------
# Browse Button
# -----------------------------
browse_button = ctk.CTkButton(
    app,
    text="📂 Browse Mods Folder",
    command=browse_folder
)
browse_button.pack(pady=25)

# -----------------------------
# Folder Label
# -----------------------------
folder_label = ctk.CTkLabel(
    app,
    text="No Mods folder selected",
    wraplength=600
)
folder_label.pack(pady=10)

# -----------------------------
# Scan Button
# -----------------------------
scan_button = ctk.CTkButton(
    app,
    text="🔍 Start Scan",
    command=start_scan
)
scan_button.pack()

# -----------------------------
# Status
# -----------------------------
status = ctk.CTkLabel(
    app,
    text="Status: Ready",
    font=("Arial", 14)
)
status.pack(side="bottom", pady=20)

# Load previously saved folder
load_settings()

# Start App
app.mainloop()