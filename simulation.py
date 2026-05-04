import tkinter as tk
from tkinter import messagebox
import random
import matplotlib.pyplot as plt


BG_COLOR = "#f4f7fb"
CARD_COLOR = "#ffffff"
PRIMARY_COLOR = "#1f4e79"
ACCENT_COLOR = "#2e8b57"
BUTTON_COLOR = "#e8eef7"
BUTTON_HOVER = "#d8e4f2"
TEXT_DARK = "#1c2833"
TEXT_MID = "#5d6d7e"
BORDER_COLOR = "#d6dde8"
RESULT_BG = "#f9fbfe"


def parse_positive_integer(value: str, field_name: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be an integer.") from exc

    if number <= 0:
        raise ValueError(f"{field_name} must be positive.")

    if number > 1_000_000:
        raise ValueError(f"{field_name} is too large. Use at most 1,000,000.")

    return number


def create_hover_button(parent, text, command, width=18, height=2):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        height=height,
        font=("Segoe UI", 11, "bold"),
        bg=BUTTON_COLOR,
        fg=TEXT_DARK,
        activebackground=BUTTON_HOVER,
        activeforeground=TEXT_DARK,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=10,
        pady=8
    )

    def on_enter(_event):
        button.config(bg=BUTTON_HOVER)

    def on_leave(_event):
        button.config(bg=BUTTON_COLOR)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)
    return button


def create_styled_entry(parent, width=18):
    return tk.Entry(
        parent,
        width=width,
        font=("Segoe UI", 13),
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        highlightcolor=PRIMARY_COLOR,
        justify="center",
        bg="#ffffff",
        fg=TEXT_DARK,
        insertbackground=TEXT_DARK,
    )


def run_coin_toss_simulation(num_tosses: int) -> dict:
    heads = 0
    tails = 0

    for _ in range(num_tosses):
        if random.choice(["H", "T"]) == "H":
            heads += 1
        else:
            tails += 1

    experimental_heads = heads / num_tosses
    experimental_tails = tails / num_tosses

    return {
        "tosses": num_tosses,
        "heads": heads,
        "tails": tails,
        "exp_heads": experimental_heads,
        "exp_tails": experimental_tails,
        "theoretical": 0.5,
    }


def build_simulation_text(result: dict) -> str:
    tosses = result["tosses"]
    heads = result["heads"]
    tails = result["tails"]
    exp_heads = result["exp_heads"]
    exp_tails = result["exp_tails"]
    theoretical = result["theoretical"]

    return (
        f"COIN TOSS SIMULATION\n"
        f"{'─' * 58}\n\n"
        f"Number of tosses:\n"
        f"{tosses}\n\n"
        f"Results:\n"
        f"Heads = {heads}\n"
        f"Tails = {tails}\n\n"
        f"Experimental probabilities:\n"
        f"P(Heads) = {exp_heads:.6f}\n"
        f"P(Tails) = {exp_tails:.6f}\n\n"
        f"Theoretical probabilities:\n"
        f"P(Heads) = {theoretical}\n"
        f"P(Tails) = {theoretical}\n\n"
        f"Difference from theory:\n"
        f"|P(Heads) - 0.5| = {abs(exp_heads - 0.5):.6f}\n"
        f"|P(Tails) - 0.5| = {abs(exp_tails - 0.5):.6f}"
    )


def plot_results(result: dict) -> None:
    labels = ["Heads", "Tails"]
    values = [result["heads"], result["tails"]]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title(f"Coin Toss Simulation ({result['tosses']} tosses)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def open_simulation_window() -> None:
    window = tk.Toplevel()
    window.withdraw()
    window.title("Coin Toss Simulation")
    window.configure(bg=BG_COLOR)
    window.geometry("1400x950")
    window.minsize(1100, 750)
    window.resizable(True, True)

    def maximize_window():
        try:
            window.attributes("-zoomed", True)
        except tk.TclError:
            try:
                window.state("zoomed")
            except tk.TclError:
                pass
        window.deiconify()

    window.after(50, maximize_window)

    def exit_fullscreen(event=None):
        try:
            window.attributes("-fullscreen", False)
        except tk.TclError:
            pass
        try:
            window.state("normal")
        except tk.TclError:
            pass

    window.bind("<Escape>", exit_fullscreen)

    main_card = tk.Frame(
        window,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    main_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.96, relheight=0.95)

    title_label = tk.Label(
        main_card,
        text="Coin Toss Simulation",
        font=("Segoe UI", 26, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack(pady=(22, 8))

    subtitle_label = tk.Label(
        main_card,
        text="Simulate repeated coin tosses and compare experimental probability with theoretical probability.",
        font=("Segoe UI", 13),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack()

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=220)
    accent_line.pack(pady=(10, 16))

    input_card = tk.Frame(
        main_card,
        bg=RESULT_BG,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    input_card.pack(padx=40, pady=(0, 14), fill="x")

    input_title = tk.Label(
        input_card,
        text="Simulation Settings",
        font=("Segoe UI", 14, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    input_title.pack(pady=(10, 8))

    input_row = tk.Frame(input_card, bg=RESULT_BG)
    input_row.pack(pady=(0, 12))

    toss_label = tk.Label(
        input_row,
        text="Number of tosses",
        font=("Segoe UI", 12, "bold"),
        bg=RESULT_BG,
        fg=TEXT_DARK
    )
    toss_label.grid(row=0, column=0, padx=(0, 12), pady=8)

    toss_entry = create_styled_entry(input_row, width=18)
    toss_entry.grid(row=0, column=1, padx=(0, 10), pady=8, ipady=6)

    note_label = tk.Label(
        input_row,
        text="Suggested values: 10, 100, 1000, 10000",
        font=("Segoe UI", 11),
        bg=RESULT_BG,
        fg=TEXT_MID
    )
    note_label.grid(row=0, column=2, padx=12, pady=8)

    button_frame = tk.Frame(main_card, bg=CARD_COLOR)
    button_frame.pack(pady=(0, 12))

    result_card = tk.Frame(
        main_card,
        bg=RESULT_BG,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    result_card.pack(padx=40, pady=(0, 14), fill="both", expand=True)

    result_title = tk.Label(
        result_card,
        text="Result",
        font=("Segoe UI", 15, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    result_title.pack(pady=(12, 8))

    result_text = tk.Text(
        result_card,
        font=("Segoe UI", 12),
        wrap="word",
        bg="#ffffff",
        fg=TEXT_DARK,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        padx=18,
        pady=16,
        spacing1=6,
        spacing2=3,
        spacing3=8,
        insertbackground=TEXT_DARK
    )
    result_text.pack(padx=18, pady=(0, 18), fill="both", expand=True)
    result_text.config(state="disabled")

    last_result = {"value": None}

    def display_result(text: str) -> None:
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, text)
        result_text.config(state="disabled")

    def run_simulation() -> None:
        try:
            tosses = parse_positive_integer(toss_entry.get(), "Number of tosses")
            result = run_coin_toss_simulation(tosses)
            last_result["value"] = result
            display_result(build_simulation_text(result))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_plot() -> None:
        if last_result["value"] is None:
            messagebox.showerror("No Data", "Run the simulation first.")
            return
        plot_results(last_result["value"])

    def clear_all() -> None:
        toss_entry.delete(0, tk.END)
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.config(state="disabled")
        last_result["value"] = None

    run_button = create_hover_button(
        button_frame,
        "Run Simulation",
        run_simulation,
        width=18,
        height=2
    )
    run_button.grid(row=0, column=0, padx=8, pady=6)

    plot_button = create_hover_button(
        button_frame,
        "Show Plot",
        show_plot,
        width=18,
        height=2
    )
    plot_button.grid(row=0, column=1, padx=8, pady=6)

    clear_button = create_hover_button(
        button_frame,
        "Clear",
        clear_all,
        width=18,
        height=2
    )
    clear_button.grid(row=0, column=2, padx=8, pady=6)