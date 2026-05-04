import tkinter as tk
from tkinter import scrolledtext


BG_COLOR = "#f4f7fb"
CARD_COLOR = "#ffffff"
PRIMARY_COLOR = "#1f4e79"
ACCENT_COLOR = "#2e8b57"
BUTTON_COLOR = "#e8eef7"
BUTTON_HOVER = "#d8e4f2"
TEXT_DARK = "#1c2833"
TEXT_MID = "#5d6d7e"
BORDER_COLOR = "#d6dde8"


class TheoryBot:
    def get_response(self, user_input: str) -> str:
        text = user_input.lower().strip()

        if not text:
            return "Please type a topic or question."

        if "help" in text or "topics" in text:
            return self.help_text()

        if "what is pi" in text or text == "pi" or text == "π":
            return self.pi_intro()

        if "monte carlo" in text:
            return self.monte_carlo_explanation()

        if "simulation" in text:
            return self.simulation_explanation()

        if "random" in text or "points" in text:
            return self.random_points_explanation()

        if "accuracy" in text or "precision" in text:
            return self.pi_accuracy_explanation()

        if "why pi matters" in text or "importance of pi" in text or "why is pi important" in text:
            return self.pi_importance_explanation()

        if "circle" in text:
            return self.circle_explanation()

        if "area" in text:
            return self.area_explanation()

        if "radius" in text:
            return self.radius_explanation()

        if "error" in text:
            return self.error_explanation()

        if "compare" in text or "3.14" in text:
            return self.compare_explanation()

        if "real life" in text or "application" in text or "applications" in text:
            return self.real_life_explanation()

        if "nasa" in text:
            return self.nasa_explanation()

        if "artemis" in text or "artemis ii" in text:
            return self.artemis_explanation()

        if "150 digits" in text or "pi digits" in text or "digits of pi" in text:
            return self.pi_150_digits_explanation()

        if "project" in text:
            return self.project_explanation()

        return (
            "I am Theory Bot.\n\n"
            "I can explain:\n"
            "- what pi is\n"
            "- Monte Carlo method\n"
            "- simulation idea\n"
            "- circle and area formulas\n"
            "- pi accuracy and error\n"
            "- why pi precision matters\n"
            "- NASA and Artemis II example\n"
            "- first 150 digits of pi\n\n"
            "Try: pi, monte carlo, accuracy, compare, nasa, artemis, pi digits, help"
        )

    def pi_intro(self) -> str:
        return (
            "π (pi) is the constant ratio of a circle's circumference to its diameter.\n\n"
            "Approximate value:\n"
            "π ≈ 3.1415926535...\n\n"
            "Important formulas:\n"
            "C = 2πr\n"
            "A = πr²\n\n"
            "In this project, pi is estimated using the Monte Carlo method."
        )

    def monte_carlo_explanation(self) -> str:
        return (
            "Monte Carlo method is a way to estimate values using randomness.\n\n"
            "For π estimation:\n"
            "1. We imagine a square with a quarter-circle inside it.\n"
            "2. We generate many random points.\n"
            "3. We count how many fall inside the quarter-circle.\n"
            "4. We estimate pi using the ratio.\n\n"
            "Formula:\n"
            "π ≈ 4 × (inside points / total points)"
        )

    def simulation_explanation(self) -> str:
        return (
            "A simulation models a process using repeated trials.\n\n"
            "Here, we simulate many random points in a square.\n"
            "From their positions, we estimate the value of π.\n\n"
            "Usually, more points give a better approximation."
        )

    def random_points_explanation(self) -> str:
        return (
            "Each random point has coordinates (x, y).\n\n"
            "For a unit quarter-circle, a point is inside if:\n"
            "x² + y² ≤ 1\n\n"
            "By checking this condition many times, we approximate the area ratio."
        )

    def pi_accuracy_explanation(self) -> str:
        return (
            "Pi accuracy means how close an approximation is to the true value of π.\n\n"
            "Examples:\n"
            "- 3.14 is rough\n"
            "- 3.14159 is better\n"
            "- 3.1415926535 is more accurate\n\n"
            "Higher accuracy reduces error in formulas involving circles, areas, and volumes."
        )

    def pi_importance_explanation(self) -> str:
        return (
            "Pi precision matters because even a small error in π affects:\n"
            "- circumference\n"
            "- area\n"
            "- volume\n"
            "- engineering calculations\n"
            "- scientific computations\n\n"
            "For small everyday tasks, 3.14 may be enough.\n"
            "For larger or more sensitive calculations, better precision is important."
        )

    def circle_explanation(self) -> str:
        return (
            "A circle is the set of all points at equal distance from a center.\n\n"
            "If the radius is r:\n"
            "C = 2πr\n"
            "A = πr²\n\n"
            "The Monte Carlo method connects circle area with point counting."
        )

    def area_explanation(self) -> str:
        return (
            "In the Monte Carlo idea, we use a quarter-circle of radius 1 inside a unit square.\n\n"
            "Area of quarter-circle = π/4\n"
            "Area of square = 1\n\n"
            "So:\n"
            "inside ratio ≈ π/4\n"
            "therefore:\n"
            "π ≈ 4 × inside ratio"
        )

    def radius_explanation(self) -> str:
        return (
            "Radius is the distance from the center of a circle to its edge.\n\n"
            "Formulas using radius:\n"
            "C = 2πr\n"
            "A = πr²\n\n"
            "As radius grows, even a small pi error can create a bigger final difference."
        )

    def error_explanation(self) -> str:
        return (
            "Estimation error is the difference between estimated pi and true pi.\n\n"
            "Formula:\n"
            "error = |estimated_pi - true_pi|\n\n"
            "Smaller error means a better estimate.\n"
            "Using more random points usually decreases the error."
        )

    def compare_explanation(self) -> str:
        return (
            "Example comparison for radius r = 1000:\n\n"
            "Using 3.14:\n"
            "A = 3.14 × 1000² = 3,140,000\n\n"
            "Using 3.1415926535:\n"
            "A ≈ 3,141,592.6535\n\n"
            "Difference ≈ 1,592.6535\n\n"
            "This shows that a small difference in pi can create a noticeable difference in results."
        )

    def real_life_explanation(self) -> str:
        return (
            "Pi is used in many real-life fields:\n"
            "- engineering\n"
            "- physics\n"
            "- astronomy\n"
            "- computer graphics\n"
            "- architecture\n"
            "- signal processing\n\n"
            "It is important whenever circles, rotation, waves, or geometry appear."
        )

    def nasa_explanation(self) -> str:
        return (
            "NASA shows that very high precision of pi is useful in advanced calculations.\n\n"
            "For normal school calculations, 3.14 is often enough.\n"
            "But for scientific and engineering work, more digits reduce error.\n\n"
            "A famous high-precision value often mentioned is:\n"
            "3.141592653589793"
        )

    def artemis_explanation(self) -> str:
        return (
            "NASA's Artemis II mission shows why precision matters.\n\n"
            "Artemis II launched on April 1, 2026 and returned on April 10, 2026.\n"
            "It was about a 10-day mission around the Moon.\n\n"
            "NASA uses π ≈ 3.141592653589793 for high-precision calculations.\n\n"
            "This shows that accurate mathematics is essential in space exploration."
        )

    def pi_150_digits_explanation(self) -> str:
        return (
            "First 150 digits of π:\n\n"
            "3.14159265358979323846264338327950288419716939937510"
            "58209749445923078164062862089986280348253421170679"
            "82148086513282306647093844609550582231725359408128\n\n"
            "π is irrational, so it never ends and never repeats."
        )

    def project_explanation(self) -> str:
        return (
            "This project combines:\n"
            "- simulation\n"
            "- visualization\n"
            "- chatbot interaction\n"
            "- mathematical explanation\n\n"
            "It does not only estimate pi numerically.\n"
            "It also teaches the theory behind the result."
        )

    def help_text(self) -> str:
        return (
            "Theory Bot topics:\n"
            "- pi\n"
            "- monte carlo\n"
            "- simulation\n"
            "- random points\n"
            "- circle\n"
            "- area\n"
            "- radius\n"
            "- accuracy\n"
            "- error\n"
            "- compare\n"
            "- nasa\n"
            "- artemis\n"
            "- pi digits\n"
            "- applications\n"
            "- project\n"
            "- help"
        )


def create_hover_button(parent, text, command, width=14, height=1):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        height=height,
        font=("Segoe UI", 10, "bold"),
        bg=BUTTON_COLOR,
        fg=TEXT_DARK,
        activebackground=BUTTON_HOVER,
        activeforeground=TEXT_DARK,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=8,
        pady=6
    )

    def on_enter(_event):
        button.config(bg=BUTTON_HOVER)

    def on_leave(_event):
        button.config(bg=BUTTON_COLOR)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)
    return button


def open_theory_bot_window() -> None:
    bot = TheoryBot()

    window = tk.Toplevel()
    window.title("Theory Bot")
    window.configure(bg=BG_COLOR)
    window.geometry("900x650")
    window.minsize(760, 560)

    main_card = tk.Frame(
        window,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    main_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.92, relheight=0.92)

    header = tk.Frame(main_card, bg=CARD_COLOR)
    header.pack(pady=(25, 8))

    title_label = tk.Label(
        header,
        text="Theory Bot",
        font=("Segoe UI", 22, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack()

    subtitle_label = tk.Label(
        header,
        text="Learn Monte Carlo method, π, NASA precision, Artemis II, and the theory behind the project",
        font=("Segoe UI", 10),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    subtitle_label.pack(pady=(6, 0))

    accent_line = tk.Frame(main_card, bg=ACCENT_COLOR, height=3, width=150)
    accent_line.pack(pady=(8, 18))

    quick_topics = tk.Label(
        main_card,
        text="Quick topics: pi, monte carlo, accuracy, error, compare, nasa, artemis, pi digits, project, help",
        font=("Segoe UI", 10, "italic"),
        bg=CARD_COLOR,
        fg=TEXT_MID
    )
    quick_topics.pack(pady=(0, 12))

    chat_box = scrolledtext.ScrolledText(
        main_card,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        bg="#f9fbfe",
        fg=TEXT_DARK,
        relief="flat",
        bd=0,
        padx=12,
        pady=12
    )
    chat_box.pack(padx=28, pady=(0, 12), fill=tk.BOTH, expand=True)

    chat_box.insert(
        tk.END,
        "Theory Bot: Hello. I can explain π, Monte Carlo simulation, accuracy, NASA precision, Artemis II, and why pi precision matters.\n"
        "Type 'help' to see all topics.\n\n"
    )
    chat_box.config(state=tk.NORMAL)

    entry_frame = tk.Frame(main_card, bg=CARD_COLOR)
    entry_frame.pack(fill="x", padx=28, pady=(0, 18))

    entry = tk.Entry(
        entry_frame,
        font=("Segoe UI", 12),
        bg="#ffffff",
        fg=TEXT_DARK,
        relief="solid",
        bd=1
    )
    entry.pack(side="left", fill="x", expand=True, padx=(0, 10), ipady=8)

    def send_message(event=None):
        user_text = entry.get().strip()
        if not user_text:
            return

        chat_box.insert(tk.END, f"You: {user_text}\n")
        response = bot.get_response(user_text)
        chat_box.insert(tk.END, f"Theory Bot: {response}\n\n")
        entry.delete(0, tk.END)
        chat_box.see(tk.END)

    send_button = create_hover_button(
        entry_frame,
        "Send",
        send_message,
        width=12,
        height=2
    )
    send_button.pack(side="left")

    entry.bind("<Return>", send_message)
    entry.focus_set()