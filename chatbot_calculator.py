import tkinter as tk
from tkinter import messagebox
import math
import re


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


SUPERSCRIPTS = {
    "0": "⁰",
    "1": "¹",
    "2": "²",
    "3": "³",
    "4": "⁴",
    "5": "⁵",
    "6": "⁶",
    "7": "⁷",
    "8": "⁸",
    "9": "⁹",
    "-": "⁻",
}


def to_superscript(number: int) -> str:
    return "".join(SUPERSCRIPTS[ch] for ch in str(number))


def pretty_power(base: str, exponent: int) -> str:
    if exponent == 0:
        return ""
    if exponent == 1:
        return base
    return f"{base}{to_superscript(exponent)}"


def get_pascal_row(n: int) -> list[int]:
    return [math.comb(n, k) for k in range(n + 1)]


def wrap_terms(terms: list[str], max_line_length: int = 72) -> str:
    lines = []
    current_line = ""

    for term in terms:
        candidate = term if not current_line else current_line + " + " + term
        if len(candidate) <= max_line_length:
            current_line = candidate
        else:
            if current_line:
                lines.append(current_line)
            current_line = term

    if current_line:
        lines.append(current_line)

    return "\n".join(lines)


def build_binomial_expansion(n: int) -> str:
    terms = []

    for k in range(n + 1):
        coefficient = math.comb(n, k)
        a_part = pretty_power("a", n - k)
        b_part = pretty_power("b", k)
        variable_part = f"{a_part}{b_part}"

        if coefficient == 1 and variable_part:
            term = variable_part
        elif variable_part:
            term = f"{coefficient}{variable_part}"
        else:
            term = str(coefficient)

        terms.append(term)

    return f"(a+b){to_superscript(n)} = " + wrap_terms(terms, max_line_length=70)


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


def parse_bot_input(message: str) -> str:
    text = message.strip().lower()

    if not text:
        return "Please enter a command."

    # 1) nCk format, example: 5C2
    match = re.fullmatch(r"(\d+)\s*c\s*(\d+)", text)
    if match:
        n = int(match.group(1))
        k = int(match.group(2))
        if k > n:
            return "k must not be greater than n."
        result = math.comb(n, k)
        return (
            f"Combination Result\n"
            f"{'─' * 44}\n\n"
            f"C({n},{k}) = {result}"
        )

    # 2) choose format, example: 10 choose 3
    match = re.fullmatch(r"(\d+)\s*choose\s*(\d+)", text)
    if match:
        n = int(match.group(1))
        k = int(match.group(2))
        if k > n:
            return "k must not be greater than n."
        result = math.comb(n, k)
        return (
            f"Combination Result\n"
            f"{'─' * 44}\n\n"
            f"C({n},{k}) = {result}"
        )

    # 3) row n
    match = re.fullmatch(r"(row|pascal row)\s*(\d+)", text)
    if match:
        n = int(match.group(2))
        row = get_pascal_row(n)
        row_string = "   ".join(str(x) for x in row)
        return (
            f"Pascal Row {n}\n"
            f"{'─' * 44}\n\n"
            f"{row_string}"
        )

    # 4) sum row n
    match = re.fullmatch(r"(sum row|sum of row|row sum)\s*(\d+)", text)
    if match:
        n = int(match.group(2))
        row = get_pascal_row(n)
        total = sum(row)
        row_expression = " + ".join(str(x) for x in row)
        return (
            f"Row Sum {n}\n"
            f"{'─' * 44}\n\n"
            f"{row_expression} = {total}\n\n"
            f"Also,\n"
            f"2{to_superscript(n)} = {2**n}"
        )

    # 5) power with ^, example: 2^8 or 5^3
    match = re.fullmatch(r"(\d+(\.\d+)?)\s*\^\s*(\d+)", text)
    if match:
        base = float(match.group(1))
        exponent = int(match.group(3))
        value = base ** exponent

        if base.is_integer():
            base_text = str(int(base))
        else:
            base_text = str(base)

        return (
            f"Power Result\n"
            f"{'─' * 44}\n\n"
            f"{base_text}{to_superscript(exponent)} = {value:.6f}"
        )

    # 6) power with word, example: 2 power 8 or 5 power 3
    match = re.fullmatch(r"(\d+(\.\d+)?)\s*power\s*(\d+)", text)
    if match:
        base = float(match.group(1))
        exponent = int(match.group(3))
        value = base ** exponent

        if base.is_integer():
            base_text = str(int(base))
        else:
            base_text = str(base)

        return (
            f"Power Result\n"
            f"{'─' * 44}\n\n"
            f"{base_text}{to_superscript(exponent)} = {value:.6f}"
        )

    # 7) power of two
    match = re.fullmatch(r"(power of two)\s*(\d+)", text)
    if match:
        n = int(match.group(2))
        return (
            f"Power of Two\n"
            f"{'─' * 44}\n\n"
            f"2{to_superscript(n)} = {2**n}"
        )

    # 😎 expand n
    match = re.fullmatch(r"expand\s*(\d+)", text)
    if match:
        n = int(match.group(1))
        if n > 100:
            return "Expansion is allowed up to n = 100."
        return (
            f"Binomial Expansion\n"
            f"{'─' * 44}\n\n"
            f"{build_binomial_expansion(n)}"
        )

    # 9) expand (a+b)^n
    match = re.fullmatch(r"expand\s*\(a\+b\)\^?(\d+)", text)
    if match:
        n = int(match.group(1))
        if n > 100:
            return "Expansion is allowed up to n = 100."
        return (
            f"Binomial Expansion\n"
            f"{'─' * 44}\n\n"
            f"{build_binomial_expansion(n)}"
        )

    # 10) circle area
    match = re.fullmatch(r"(circle area)\s*(\d+(\.\d+)?)", text)
    if match:
        r = float(match.group(2))
        area = math.pi * r * r
        return (
            f"Circle Area\n"
            f"{'─' * 44}\n\n"
            f"Formula: πr²\n"
            f"r = {r}\n\n"
            f"Area = {area:.6f}"
        )

    # 11) circumference
    match = re.fullmatch(r"(circumference|circle circumference)\s*(\d+(\.\d+)?)", text)
    if match:
        r = float(match.group(2))
        c = 2 * math.pi * r
        return (
            f"Circumference\n"
            f"{'─' * 44}\n\n"
            f"Formula: 2πr\n"
            f"r = {r}\n\n"
            f"Circumference = {c:.6f}"
        )

    # 12) sphere volume
    match = re.fullmatch(r"(sphere volume)\s*(\d+(\.\d+)?)", text)
    if match:
        r = float(match.group(2))
        v = (4 / 3) * math.pi * (r ** 3)
        return (
            f"Sphere Volume\n"
            f"{'─' * 44}\n\n"
            f"Formula: (4/3)πr³\n"
            f"r = {r}\n\n"
            f"Volume = {v:.6f}"
        )

    # 13) cylinder volume
    match = re.fullmatch(r"(cylinder volume)\s*(\d+(\.\d+)?)\s*(\d+(\.\d+)?)", text)
    if match:
        r = float(match.group(2))
        h = float(match.group(4))
        v = math.pi * (r ** 2) * h
        return (
            f"Cylinder Volume\n"
            f"{'─' * 44}\n\n"
            f"Formula: πr²h\n"
            f"r = {r}, h = {h}\n\n"
            f"Volume = {v:.6f}"
        )

    return (
        "I did not understand that command.\n\n"
        "Try one of these:\n"
        "• 5C2\n"
        "• 10 choose 3\n"
        "• row 6\n"
        "• sum row 5\n"
        "• 2^8\n"
        "• 2 power 8\n"
        "• 5^3\n"
        "• 5 power 3\n"
        "• expand 4\n"
        "• circle area 5\n"
        "• circumference 5\n"
        "• sphere volume 3\n"
        "• cylinder volume 3 10"
    )


def open_calculator_bot_window() -> None:
    window = tk.Toplevel()
    window.withdraw()
    window.title("Calculator Bot")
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
        text="Calculator Bot",
        font=("Segoe UI", 26, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack(pady=(22, 8))

    subtitle_label = tk.Label(
        main_card,
        text="Ask for combinations, Pascal rows, row sums, powers, geometry formulas, and binomial expansions.",
        font=("Segoe UI", 13),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack()

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=180)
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
        text="Enter a command",
        font=("Segoe UI", 14, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    input_title.pack(pady=(10, 8))

    input_row = tk.Frame(input_card, bg=RESULT_BG)
    input_row.pack(pady=(0, 12), fill="x", padx=30)

    entry = tk.Entry(
        input_row,
        font=("Segoe UI", 13),
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        highlightcolor=PRIMARY_COLOR,
        bg="#ffffff",
        fg=TEXT_DARK,
        insertbackground=TEXT_DARK
    )
    entry.pack(fill="x", ipady=8)

    hint_label = tk.Label(
        input_card,
        text="Examples: 5C2 • row 6 • 2^8 • 2 power 8 • circle area 5 • sphere volume 3",
        font=("Segoe UI", 11),
        bg=RESULT_BG,
        fg=TEXT_MID
    )
    hint_label.pack(pady=(0, 10))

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
        text="Bot Response",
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

    def display_result(text: str) -> None:
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, text)
        result_text.config(state="disabled")

    def send_message() -> None:
        message = entry.get().strip()
        response = parse_bot_input(message)
        display_result(response)

    def clear_all() -> None:
        entry.delete(0, tk.END)
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.config(state="disabled")

    send_button = create_hover_button(
        button_frame,
        "Send",
        send_message,
        width=18,
        height=2
    )
    send_button.grid(row=0, column=0, padx=8, pady=6)

    clear_button = create_hover_button(
        button_frame,
        "Clear",
        clear_all,
        width=18,
        height=2
    )
    clear_button.grid(row=0, column=1, padx=8, pady=6)

    entry.bind("<Return>", lambda event: send_message())





