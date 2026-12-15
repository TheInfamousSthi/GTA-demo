import os
import tkinter as tk
from pathlib import Path
from datetime import datetime

APP_NAME = "Grand Theft Auto VI"


def run_demo():
    # Current-user Startup folder (shell:startup -> %APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup)
    startup_dir = (
        Path(os.environ["APPDATA"])
        / "Microsoft"
        / "Windows"
        / "Start Menu"
        / "Programs"
        / "Startup"
    )
    demo_dir = startup_dir / "CybersecurityDemo"
    demo_dir.mkdir(parents=True, exist_ok=True)

    marker = demo_dir / "startup_simulation.txt"

    marker.write_text(
        "CYBERSECURITY PRESENTATION DEMONSTRATION\n"
        "========================================\n"
        f"Created: {datetime.now()}\n\n"
        "This file demonstrates how an untrusted installer "
        "could place files in the current user's Startup folder.\n\n"
        "Demonstration activity:\n"
        "- Installer executed\n"
        "- Demonstration file written to shell:startup\\CybersecurityDemo\n"
        "- No executable or script was registered to launch at logon\n",
        encoding="utf-8",
    )

    root = tk.Tk()
    root.title(APP_NAME)
    root.geometry("460x340")
    root.resizable(False, False)
    root.configure(bg="#10121c")

    tk.Label(
        root,
        text="GRAND THEFT AUTO VI",
        font=("Arial", 24, "bold"),
        fg="#ff4caa",
        bg="#10121c",
    ).pack(pady=(25, 8))

    tk.Label(
        root,
        text="INSTALLATION FAILED",
        font=("Arial", 16, "bold"),
        fg="#ff5555",
        bg="#10121c",
    ).pack(pady=8)

    tk.Label(
        root,
        text="Your PC does not meet the minimum\n"
        "system requirements.",
        font=("Arial", 11),
        fg="white",
        bg="#10121c",
        justify="center",
    ).pack(pady=10)

    tk.Label(
        root,
        text="Cybersecurity demonstration activity:",
        font=("Arial", 10, "bold"),
        fg="#ffb84d",
        bg="#10121c",
    ).pack(pady=(12, 5))

    tk.Label(
        root,
        text="✓ Installer executed\n"
        "✓ File written to shell:startup\n"
        "✓ Demo artifact placed in Startup\n"
        "✓ No auto-run executable added",
        font=("Consolas", 10),
        fg="#72e6a0",
        bg="#10121c",
        justify="left",
    ).pack(pady=5)

    tk.Label(
        root,
        text="DEMONSTRATION ONLY — REMOVE ARTIFACT AFTER DEMO",
        font=("Arial", 8, "bold"),
        fg="#ffb84d",
        bg="#10121c",
    ).pack(pady=12)

    tk.Button(
        root,
        text="CLOSE",
        command=root.destroy,
        bg="#ff4caa",
        fg="white",
        activebackground="#d82b87",
        font=("Arial", 10, "bold"),
        relief="flat",
        width=18,
        pady=8,
    ).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    run_demo()