import tkinter as tk

BG_COLOR = "#f4f7fb"
CARD_COLOR = "#ffffff"
PRIMARY_COLOR = "#1f4e79"
TEXT_DARK = "#1c2833"
TEXT_MID = "#5d6d7e"
BORDER_COLOR = "#d6dde8"


def open_help_window():
    window = tk.Toplevel()
    window.title("Help")
    window.geometry("800x600")
    window.configure(bg=BG_COLOR)

    main_card = tk.Frame(
        window,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    main_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.92, relheight=0.92)

    title = tk.Label(
        main_card,
        text="Help & Documentation",
        font=("Segoe UI", 20, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title.pack(pady=15)

    text = tk.Text(
        main_card,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        bg="#f9fbfe",
        fg=TEXT_DARK,
        relief="flat"
    )
    text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

    content = """
📌 ABOUT THIS APP
This application combines combinatorics, probability, and simulations.

Modules:
- Combinatorics Converter
- Pascal & Binomial Visualizer
- Coin Toss Simulation
- Monte Carlo Pi Estimation
- Calculator Bot
- Theory Bot


📌 HOW TO USE
1. Choose a module from the main menu
2. Enter required inputs
3. Click calculate / run
4. For chatbots, type your question


📌 MONTE CARLO PI
The app estimates π using random points.

Formula:
π ≈ 4 × (points inside circle / total points)

More points → better accuracy


📌 WHY PI ACCURACY MATTERS
Small errors in π affect:
- Area
- Volume
- Engineering calculations

Example:
3.14 vs 3.1415926535 can create large differences for big values


📌 REAL WORLD (NASA)
NASA uses:
π ≈ 3.141592653589793

This level of precision is enough for space missions like Artemis.


📌 PROJECT IDEA
This project combines:
- Simulation
- Visualization
- Mathematical explanation
- Chatbot interaction

It is both a computational and educational tool.


📌 TECHNOLOGIES
- Python
- Tkinter (GUI)
- Matplotlib (visualization)
- AI-assisted development
"""

    text.insert(tk.END, content)
    text.config(state="disabled")