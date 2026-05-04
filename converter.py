import tkinter as tk
from tkinter import messagebox
import math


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


def combination(n: int, k: int) -> int:
    return math.comb(n, k)


def get_pascal_row(n: int) -> list[int]:
    return [math.comb(n, k) for k in range(n + 1)]


def row_sum(n: int) -> int:
    return sum(get_pascal_row(n))


def power_of_two(n: int) -> int:
    return 2 ** n


def parse_nonnegative_integer(value: str, field_name: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be an integer.") from exc

    if number < 0:
        raise ValueError(f"{field_name} must be nonnegative.")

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
    entry = tk.Entry(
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
    return entry


def open_converter_window() -> None:
    window = tk.Toplevel()
    window.withdraw()
    window.title("Combinatorics Converter")
    window.configure(bg=BG_COLOR)
    window.geometry("1280x820")
    window.minsize(1200, 780)
    window.resizable(True, True)

    def center_window():
        window.update_idletasks()
        width = 1280
        height = 820
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        window.geometry(f"{width}x{height}+{x}+{y}")
        window.deiconify()

    def go_fullscreen(event=None):
        try:
            window.attributes("-zoomed", True)
        except tk.TclError:
            try:
                window.state("zoomed")
            except tk.TclError:
                pass

    def exit_fullscreen(event=None):
        try:
            window.attributes("-fullscreen", False)
        except tk.TclError:
            pass
        try:
            window.state("normal")
        except tk.TclError:
            pass
        center_window()

    window.bind("<F11>", go_fullscreen)
    window.bind("<Escape>", exit_fullscreen)
    window.after(50, center_window)

    main_card = tk.Frame(
        window,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    main_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.94, relheight=0.90)

    title_label = tk.Label(
        main_card,
        text="Combinatorics Converter",
        font=("Segoe UI", 24, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack(pady=(16, 6))

    subtitle_label = tk.Label(
        main_card,
        text="Calculate nCk, generate Pascal rows, and compare row sums with powers of 2.",
        font=("Segoe UI", 12),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack()

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=150)
    accent_line.pack(pady=(8, 12))

    input_card = tk.Frame(
        main_card,
        bg=RESULT_BG,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    input_card.pack(padx=28, pady=(0, 10), fill="x")

    input_title = tk.Label(
        input_card,
        text="Input Values",
        font=("Segoe UI", 13, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    input_title.pack(pady=(10, 6))

    input_row = tk.Frame(input_card, bg=RESULT_BG)
    input_row.pack(pady=(0, 10))

    n_block = tk.Frame(input_row, bg=RESULT_BG)
    n_block.grid(row=0, column=0, padx=30)

    n_label = tk.Label(
        n_block,
        text="Enter n",
        font=("Segoe UI", 11, "bold"),
        bg=RESULT_BG,
        fg=TEXT_DARK
    )
    n_label.pack(pady=(0, 6))

    n_entry = create_styled_entry(n_block, width=18)
    n_entry.pack(ipady=6)

    k_block = tk.Frame(input_row, bg=RESULT_BG)
    k_block.grid(row=0, column=1, padx=30)

    k_label = tk.Label(
        k_block,
        text="Enter k",
        font=("Segoe UI", 11, "bold"),
        bg=RESULT_BG,
        fg=TEXT_DARK
    )
    k_label.pack(pady=(0, 6))

    k_entry = create_styled_entry(k_block, width=18)
    k_entry.pack(ipady=6)

    button_frame = tk.Frame(main_card, bg=CARD_COLOR)
    button_frame.pack(pady=(0, 8))

    result_card = tk.Frame(
        main_card,
        bg=RESULT_BG,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    result_card.pack(padx=28, pady=(0, 10), fill="both", expand=True)

    result_title = tk.Label(
        result_card,
        text="Result",
        font=("Segoe UI", 14, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    result_title.pack(pady=(10, 6))

    result_text = tk.Text(
        result_card,
        font=("Segoe UI", 11),
        wrap="word",
        bg="#ffffff",
        fg=TEXT_DARK,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        padx=16,
        pady=14,
        spacing1=5,
        spacing2=3,
        spacing3=6,
        insertbackground=TEXT_DARK
    )
    result_text.pack(padx=16, pady=(0, 14), fill="both", expand=True)
    result_text.config(state="disabled")

    def display_result(text: str) -> None:
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, text)
        result_text.config(state="disabled")

    def calculate_nck() -> None:
        try:
            n = parse_nonnegative_integer(n_entry.get(), "n")
            k = parse_nonnegative_integer(k_entry.get(), "k")

            if k > n:
                raise ValueError("k must not be greater than n.")

            result = combination(n, k)
            display_result(
                f"COMBINATION RESULT\n"
                f"{'─' * 52}\n\n"
                f"C({n}, {k}) = {result}\n\n"
                f"This is the number of ways to choose {k} items from {n} items."
            )

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_pascal_row() -> None:
        try:
            n = parse_nonnegative_integer(n_entry.get(), "n")
            row = get_pascal_row(n)
            row_string = "   ".join(str(x) for x in row)

            display_result(
                f"PASCAL ROW {n}\n"
                f"{'─' * 52}\n\n"
                f"{row_string}\n\n"
                f"Number of elements: {len(row)}"
            )

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_row_sum() -> None:
        try:
            n = parse_nonnegative_integer(n_entry.get(), "n")
            row = get_pascal_row(n)
            total = row_sum(n)
            power_value = power_of_two(n)
            row_string = " + ".join(str(x) for x in row)

            display_result(
                f"ROW SUM IDENTITY\n"
                f"{'─' * 52}\n\n"
                f"Pascal row {n}:\n"
                f"{row_string}\n\n"
                f"Sum of row {n} = {total}\n"
                f"2^{n} = {power_value}\n\n"
                f"So the sum of coefficients in row {n} is equal to 2^{n}."
            )

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def clear_fields() -> None:
        n_entry.delete(0, tk.END)
        k_entry.delete(0, tk.END)
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.config(state="disabled")

    nck_button = create_hover_button(
        button_frame,
        "Calculate nCk",
        calculate_nck,
        width=18,
        height=2
    )
    nck_button.grid(row=0, column=0, padx=8, pady=6)

    pascal_button = create_hover_button(
        button_frame,
        "Show Pascal Row",
        show_pascal_row,
        width=18,
        height=2
    )
    pascal_button.grid(row=0, column=1, padx=8, pady=6)

    sum_button = create_hover_button(
        button_frame,
        "Show Row Sum",
        show_row_sum,
        width=18,
        height=2
    )
    sum_button.grid(row=0, column=2, padx=8, pady=6)

    clear_button = create_hover_button(
        button_frame,
        "Clear",
        clear_fields,
        width=18,
        height=2
    )
    clear_button.grid(row=1, column=1, padx=8, pady=6)