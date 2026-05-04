import tkinter as tk
from converter import open_converter_window
from proof_visualizer import open_proof_visualizer_window
from simulation import open_simulation_window
from chatbot_calculator import open_calculator_bot_window
from pi_simulation import open_pi_simulation_window
from chatbot_theory import open_theory_bot_window
from help_window import open_help_window


BG_COLOR = "#f4f7fb"
CARD_COLOR = "#ffffff"
PRIMARY_COLOR = "#1f4e79"
ACCENT_COLOR = "#2e8b57"
BUTTON_COLOR = "#e8eef7"
BUTTON_HOVER = "#d8e4f2"
TEXT_DARK = "#1c2833"
TEXT_MID = "#5d6d7e"
BORDER_COLOR = "#d6dde8"


def create_hover_button(parent, text, command, width=26, height=2):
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


def main() -> None:
    root = tk.Tk()
    root.withdraw()
    root.title("Probability & Combinatorics Lab")
    root.configure(bg=BG_COLOR)
    root.geometry("1280x820")
    root.minsize(1180, 760)
    root.resizable(True, True)

    def center_window():
        root.update_idletasks()
        width = 1280
        height = 820
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        root.geometry(f"{width}x{height}+{x}+{y}")
        root.deiconify()

    def go_fullscreen(event=None) -> None:
        try:
            root.attributes("-zoomed", True)
        except tk.TclError:
            try:
                root.state("zoomed")
            except tk.TclError:
                pass

    def exit_fullscreen(event=None) -> None:
        try:
            root.attributes("-fullscreen", False)
        except tk.TclError:
            pass
        try:
            root.state("normal")
        except tk.TclError:
            pass
        center_window()

    root.bind("<F11>", go_fullscreen)
    root.bind("<Escape>", exit_fullscreen)
    root.after(50, center_window)

    main_card = tk.Frame(
        root,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    main_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.88, relheight=0.82)

    header = tk.Frame(main_card, bg=CARD_COLOR)
    header.pack(pady=(26, 8))

    title_label = tk.Label(
        header,
        text="Probability & Combinatorics Lab",
        font=("Segoe UI", 24, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack()

    subtitle_label = tk.Label(
        header,
        text="Interactive visual app for Pascal's Triangle, Binomial Theorem, and Probability",
        font=("Segoe UI", 11),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack(pady=(8, 0))

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=150)
    accent_line.pack(pady=(8, 14))

    section_label = tk.Label(
        main_card,
        text="Choose a module",
        font=("Segoe UI", 13, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_DARK
    )
    section_label.pack(pady=(0, 14))

    button_grid = tk.Frame(main_card, bg=CARD_COLOR)
    button_grid.pack(pady=6)

    converter_button = create_hover_button(
        button_grid,
        "Combinatorics Converter",
        open_converter_window
    )
    converter_button.grid(row=0, column=0, padx=12, pady=8)

    visualizer_button = create_hover_button(
        button_grid,
        "Pascal & Binomial Visualizer",
        open_proof_visualizer_window
    )
    visualizer_button.grid(row=0, column=1, padx=12, pady=8)

    simulation_button = create_hover_button(
        button_grid,
        "Coin Toss Simulation",
        open_simulation_window
    )
    simulation_button.grid(row=1, column=0, padx=12, pady=8)

    pi_button = create_hover_button(
        button_grid,
        "Monte Carlo Pi Estimation",
        open_pi_simulation_window
    )
    pi_button.grid(row=1, column=1, padx=12, pady=8)

    calculator_bot_button = create_hover_button(
        button_grid,
        "Calculator Bot",
        open_calculator_bot_window
    )
    calculator_bot_button.grid(row=2, column=0, padx=12, pady=8)

    theory_bot_button = create_hover_button(
        button_grid,
        "Theory Bot",
        open_theory_bot_window
    )
    theory_bot_button.grid(row=2, column=1, padx=12, pady=8)

    help_button = create_hover_button(
        button_grid,
        "Help",
        open_help_window
    )
    help_button.grid(row=3, column=0, columnspan=2, padx=12, pady=8)

    info_box = tk.Frame(
        main_card,
        bg="#f9fbfe",
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    info_box.pack(pady=(18, 10), padx=60, fill="x")

    info_title = tk.Label(
        info_box,
        text="Project Focus",
        font=("Segoe UI", 11, "bold"),
        bg="#f9fbfe",
        fg=PRIMARY_COLOR
    )
    info_title.pack(pady=(10, 4))

    info_text = tk.Label(
        info_box,
        text=(
            "This app combines combinatorics, visual proofs, chatbots, and probability experiments.\n"
            "Explore Pascal rows, binomial expansion, simulations, and Monte Carlo π estimation."
        ),
        font=("Segoe UI", 10),
        bg="#f9fbfe",
        fg=TEXT_MID,
        justify="center"
    )
    info_text.pack(pady=(0, 10))

    footer_label = tk.Label(
        main_card,
        text="Tip: Press F11 for fullscreen and Esc to return.",
        font=("Segoe UI", 9, "italic"),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    footer_label.pack(pady=(2, 8))

    root.mainloop()


if __name__ == "__main__":
    main()
    