import tkinter as tk
from tkinter import messagebox
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


# -------------------- COLORS --------------------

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

ROW_COLORS = [
    "#dff0d8", "#d9e2f3", "#fce4d6", "#eadcf8",
    "#f9f1c7", "#d9f0f0", "#f8d9f8", "#fde2e4",
    "#e2f0cb", "#ddebf7"
]

EDGE_COLORS = [
    "#5a9a5a", "#5a6fb0", "#b86b5e", "#9b59b6",
    "#a3a64d", "#4ea3a3", "#b03fa9", "#c26d7c",
    "#7aa64c", "#5b8db8"
]


# -------------------- SUPERSCRIPTS --------------------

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


# -------------------- PARSING --------------------

def parse_n(value: str) -> int:
    try:
        n = int(value)
    except ValueError as exc:
        raise ValueError("n must be an integer.") from exc

    if n < 0:
        raise ValueError("n must be nonnegative.")
    if n > 100:
        raise ValueError("Maximum allowed value for expansion/proof is 100.")

    return n


def parse_triangle_n(value: str) -> int:
    n = parse_n(value)
    if n > 20:
        raise ValueError("Maximum allowed value for Pascal Triangle drawing is 20.")
    return n


# -------------------- MATH --------------------

def get_pascal_row(n: int) -> list[int]:
    return [math.comb(n, k) for k in range(n + 1)]


def wrap_terms(terms: list[str], max_line_length: int = 78) -> str:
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

    return f"(a+b){to_superscript(n)} = " + wrap_terms(terms, max_line_length=76)


def build_row_and_expansion_text(n: int) -> str:
    row = get_pascal_row(n)
    row_string = "   ".join(str(x) for x in row)
    expansion = build_binomial_expansion(n)

    return (
        f"ROW {n}\n"
        f"{'─' * 58}\n\n"
        f"Pascal row:\n"
        f"{row_string}\n\n"
        f"Expansion:\n"
        f"{expansion}"
    )


def build_sum_proof_text(n: int) -> str:
    row = get_pascal_row(n)
    total = sum(row)
    row_expression = " + ".join(str(x) for x in row)

    return (
        f"SUM PROOF FOR ROW {n}\n"
        f"{'─' * 58}\n\n"
        f"Row {n}:\n"
        f"{row_expression}\n\n"
        f"Sum of coefficients = {total}\n"
        f"2{to_superscript(n)} = {2**n}\n\n"
        f"Reason:\n"
        f"In the expansion of (a+b){to_superscript(n)}, the coefficients are exactly the numbers\n"
        f"from Pascal row {n}.\n\n"
        f"If we substitute a = 1 and b = 1, then:\n"
        f"(1+1){to_superscript(n)} = sum of coefficients\n"
        f"2{to_superscript(n)} = sum of coefficients\n\n"
        f"So the sum of coefficients in row {n} is 2{to_superscript(n)}."
    )


def build_full_expansion_text(n: int) -> str:
    row = get_pascal_row(n)
    row_string = "   ".join(str(x) for x in row)
    row_sum_expression = " + ".join(str(x) for x in row)
    total = sum(row)
    expansion = build_binomial_expansion(n)

    return (
        f"FULL EXPANSION OF (a+b){to_superscript(n)}\n"
        f"{'─' * 64}\n\n"
        f"Pascal row:\n"
        f"{row_string}\n\n"
        f"Expansion:\n"
        f"{expansion}\n\n"
        f"Row sum:\n"
        f"{row_sum_expression} = {total}\n\n"
        f"Power identity:\n"
        f"2{to_superscript(n)} = {2**n}"
    )


def build_induction_proof_text(n: int) -> str:
    example = build_binomial_expansion(n)

    return (
        "BINOMIAL THEOREM — PROOF BY MATHEMATICAL INDUCTION\n"
        + "─" * 72
        + "\n\n"
        + "Claim:\n"
        + "For every natural number n,\n\n"
        + "(a+b)ⁿ = Σ[k=0 to n] C(n,k) aⁿ⁻ᵏ bᵏ\n\n"
        + "Base case: n = 1\n"
        + "──────────────────────────\n"
        + "(a+b)¹ = a+b\n"
        + "Also,\n"
        + "C(1,0)a + C(1,1)b = 1·a + 1·b = a+b\n"
        + "So the statement is true for n = 1.\n\n"
        + "Induction hypothesis:\n"
        + "──────────────────────────\n"
        + "Assume for some m ≥ 1 that\n"
        + "(a+b)ᵐ = Σ[k=0 to m] C(m,k) aᵐ⁻ᵏ bᵏ.\n\n"
        + "Induction step:\n"
        + "──────────────────────────\n"
        + "We must prove the formula for m+1.\n\n"
        + "(a+b)ᵐ⁺¹ = (a+b)(a+b)ᵐ\n\n"
        + "Using the induction hypothesis:\n"
        + "(a+b)ᵐ⁺¹ = (a+b) Σ[k=0 to m] C(m,k) aᵐ⁻ᵏ bᵏ\n\n"
        + "Distribute:\n"
        + "(a+b)ᵐ⁺¹ = Σ[k=0 to m] C(m,k) aᵐ⁺¹⁻ᵏ bᵏ\n"
        + "          + Σ[k=0 to m] C(m,k) aᵐ⁻ᵏ bᵏ⁺¹\n\n"
        + "Now shift the index in the second sum and combine like terms.\n"
        + "The coefficient of aᵐ⁺¹⁻ʳ bʳ becomes:\n\n"
        + "C(m,r) + C(m,r-1)\n\n"
        + "By Pascal's identity,\n"
        + "C(m,r) + C(m,r-1) = C(m+1,r).\n\n"
        + "Therefore,\n"
        + "(a+b)ᵐ⁺¹ = Σ[r=0 to m+1] C(m+1,r) aᵐ⁺¹⁻ʳ bʳ.\n\n"
        + "So the statement is true for m+1.\n\n"
        + "Conclusion:\n"
        + "──────────────────────────\n"
        + "By mathematical induction, the binomial theorem is true for all natural numbers n.\n\n"
        + f"Example for n = {n}:\n{example}"
    )


# -------------------- UI HELPERS --------------------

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


# -------------------- TRIANGLE DRAWING --------------------

def draw_pascal_triangle(n: int) -> None:
    rows = [[math.comb(i, j) for j in range(i + 1)] for i in range(n + 1)]

    box_w = 1.0
    box_h = 0.8
    formula_w = 2.5
    summary_w = 5.4
    triangle_gap = 3.4
    summary_gap = 1.2
    left_x = 0.6
    top_y = n + 2

    fig_width = max(18, 0.95 * n + 18)
    fig_height = max(9, 0.68 * n + 4)

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))
    fig.patch.set_facecolor("#f8fbff")
    ax.set_facecolor("#f8fbff")

    title_x = left_x + triangle_gap + n / 2 + 6

    ax.text(
        title_x,
        top_y + 1.3,
        "Pascal Triangle",
        fontsize=24,
        fontweight="bold",
        ha="center",
        color="#123b5d"
    )
    ax.text(
        title_x,
        top_y + 0.5,
        "Each row shows coefficients, row sum, and the matching power of 2",
        fontsize=12,
        ha="center",
        color="#4c6a85"
    )

    for i in range(n + 1):
        y = top_y - i * 1.0
        fill = ROW_COLORS[i % len(ROW_COLORS)]
        edge = EDGE_COLORS[i % len(EDGE_COLORS)]

        formula_x = left_x
        formula_box = Rectangle(
            (formula_x, y - box_h / 2),
            formula_w,
            box_h,
            facecolor=fill,
            edgecolor=edge,
            linewidth=1.7
        )
        ax.add_patch(formula_box)

        ax.text(
            formula_x + formula_w / 2,
            y,
            f"(a+b)$^{{{i}}}$",
            ha="center",
            va="center",
            fontsize=12,
            fontweight="bold",
            color="#202a33"
        )

        arrow_start_x = formula_x + formula_w + 0.08
        row_start_x = left_x + triangle_gap + (n - i) / 2

        ax.annotate(
            "",
            xy=(row_start_x - 0.1, y),
            xytext=(arrow_start_x, y),
            arrowprops=dict(arrowstyle="->", lw=1.4, color="#0b3954")
        )

        for j, value in enumerate(rows[i]):
            x = row_start_x + j * box_w
            rect = Rectangle(
                (x, y - box_h / 2),
                box_w,
                box_h,
                facecolor=fill,
                edgecolor=edge,
                linewidth=1.3
            )
            ax.add_patch(rect)

            if value < 100:
                font_size = 12
            elif value < 10000:
                font_size = 9
            elif value < 1000000:
                font_size = 7
            else:
                font_size = 6

            ax.text(
                x + box_w / 2,
                y,
                str(value),
                ha="center",
                va="center",
                fontsize=font_size,
                fontweight="bold",
                color="#202a33"
            )

        row_sum_value = sum(rows[i])
        summary_x = row_start_x + i * box_w + summary_gap

        summary_box = Rectangle(
            (summary_x, y - box_h / 2),
            summary_w,
            box_h,
            facecolor="#ffffff",
            edgecolor="#aab7c4",
            linewidth=1.1
        )
        ax.add_patch(summary_box)

        ax.text(
            summary_x + summary_w / 2,
            y,
            f"sum = {row_sum_value}   |   2^{i} = {2**i}",
            ha="center",
            va="center",
            fontsize=10,
            color="#2f3e4d"
        )

    ax.set_xlim(0, left_x + triangle_gap + n + summary_w + 10)
    ax.set_ylim(top_y - (n + 1) - 1, top_y + 2)
    ax.axis("off")
    plt.show()


# -------------------- MAIN WINDOW --------------------

def open_proof_visualizer_window() -> None:
    window = tk.Toplevel()
    window.withdraw()
    window.title("Pascal & Newton Binomial Visualizer")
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
        text="Pascal & Newton Binomial Visualizer",
        font=("Segoe UI", 26, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack(pady=(22, 8))

    subtitle_label = tk.Label(
        main_card,
        text="Expansion up to n = 100, triangle drawing up to n = 20, and induction proof included.",
        font=("Segoe UI", 13),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack()

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=260)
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
        text="Choose n",
        font=("Segoe UI", 14, "bold"),
        bg=RESULT_BG,
        fg=PRIMARY_COLOR
    )
    input_title.pack(pady=(10, 8))

    input_row = tk.Frame(input_card, bg=RESULT_BG)
    input_row.pack(pady=(0, 12))

    n_label = tk.Label(
        input_row,
        text="Enter n",
        font=("Segoe UI", 12, "bold"),
        bg=RESULT_BG,
        fg=TEXT_DARK
    )
    n_label.grid(row=0, column=0, padx=(0, 12), pady=8)

    n_entry = create_styled_entry(input_row, width=18)
    n_entry.grid(row=0, column=1, padx=(0, 10), pady=8, ipady=6)

    note_label = tk.Label(
        input_row,
        text="Expansion / proof max: 100    •    Triangle max: 20",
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

    output_text = tk.Text(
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
    output_text.pack(padx=18, pady=(0, 18), fill="both", expand=True)
    output_text.config(state="disabled")

    def display_text(text: str) -> None:
        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, text)
        output_text.config(state="disabled")

    def get_n_for_expansion() -> int:
        return parse_n(n_entry.get())

    def get_n_for_triangle() -> int:
        return parse_triangle_n(n_entry.get())

    def show_row_and_expansion() -> None:
        try:
            display_text(build_row_and_expansion_text(get_n_for_expansion()))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_sum_proof() -> None:
        try:
            display_text(build_sum_proof_text(get_n_for_expansion()))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_triangle() -> None:
        try:
            draw_pascal_triangle(get_n_for_triangle())
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_induction_proof() -> None:
        try:
            display_text(build_induction_proof_text(get_n_for_expansion()))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_full_expansion() -> None:
        try:
            display_text(build_full_expansion_text(get_n_for_expansion()))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def clear_all() -> None:
        n_entry.delete(0, tk.END)
        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.config(state="disabled")

    row_button = create_hover_button(
        button_frame,
        "Show Row & Expansion",
        show_row_and_expansion,
        width=20,
        height=2
    )
    row_button.grid(row=0, column=0, padx=8, pady=6)

    proof_button = create_hover_button(
        button_frame,
        "Show Sum Proof",
        show_sum_proof,
        width=18,
        height=2
    )
    proof_button.grid(row=0, column=1, padx=8, pady=6)

    triangle_button = create_hover_button(
        button_frame,
        "Draw Pascal Triangle",
        show_triangle,
        width=20,
        height=2
    )
    triangle_button.grid(row=0, column=2, padx=8, pady=6)

    induction_button = create_hover_button(
        button_frame,
        "Induction Proof",
        show_induction_proof,
        width=18,
        height=2
    )
    induction_button.grid(row=1, column=0, padx=8, pady=6)

    full_expansion_button = create_hover_button(
        button_frame,
        "Full Expansion",
        show_full_expansion,
        width=18,
        height=2
    )
    full_expansion_button.grid(row=1, column=1, padx=8, pady=6)

    clear_button = create_hover_button(
        button_frame,
        "Clear",
        clear_all,
        width=18,
        height=2
    )
    clear_button.grid(row=1, column=2, padx=8, pady=6)