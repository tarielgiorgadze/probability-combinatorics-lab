import tkinter as tk
from tkinter import messagebox
import random
import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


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

    if number > 100000:
        raise ValueError(f"{field_name} is too large. Use at most 100000.")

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


def generate_pi_points(num_points: int) -> dict:
    inside_x = []
    inside_y = []
    outside_x = []
    outside_y = []
    classifications = []

    inside_count = 0
    estimates = []
    errors = []
    sample_sizes = []

    for i in range(1, num_points + 1):
        x = random.random()
        y = random.random()

        if x * x + y * y <= 1:
            inside_count += 1
            inside_x.append(x)
            inside_y.append(y)
            classifications.append((x, y, True))
        else:
            outside_x.append(x)
            outside_y.append(y)
            classifications.append((x, y, False))

        current_pi = 4 * inside_count / i
        current_error = abs(math.pi - current_pi)

        estimates.append(current_pi)
        errors.append(current_error)
        sample_sizes.append(i)

    estimated_pi = estimates[-1]
    error = errors[-1]

    return {
        "num_points": num_points,
        "inside_count": inside_count,
        "outside_count": num_points - inside_count,
        "estimated_pi": estimated_pi,
        "actual_pi": math.pi,
        "error": error,
        "inside_x": inside_x,
        "inside_y": inside_y,
        "outside_x": outside_x,
        "outside_y": outside_y,
        "classifications": classifications,
        "estimates": estimates,
        "errors": errors,
        "sample_sizes": sample_sizes,
    }


def build_result_text(result: dict) -> str:
    return (
        f"MONTE CARLO π ESTIMATION\n"
        f"{'─' * 58}\n\n"
        f"Number of random points:\n"
        f"{result['num_points']}\n\n"
        f"Points inside quarter circle:\n"
        f"{result['inside_count']}\n\n"
        f"Points outside quarter circle:\n"
        f"{result['outside_count']}\n\n"
        f"Estimated π:\n"
        f"{result['estimated_pi']:.10f}\n\n"
        f"Actual π:\n"
        f"{result['actual_pi']:.10f}\n\n"
        f"Absolute error:\n"
        f"{result['error']:.10f}"
    )


def animate_pi_simulation(result: dict):
    classifications = result["classifications"]
    total_points = len(classifications)

    if total_points <= 500:
        step = 1
        interval = 20
    elif total_points <= 5000:
        step = 25
        interval = 20
    elif total_points <= 20000:
        step = 100
        interval = 20
    else:
        step = 250
        interval = 15

    fig, ax = plt.subplots(figsize=(7, 7))
    fig.patch.set_facecolor("#f8fbff")
    ax.set_facecolor("#ffffff")

    inside_scatter = ax.scatter([], [], s=8, alpha=0.7, label="Inside")
    outside_scatter = ax.scatter([], [], s=8, alpha=0.7, label="Outside")

    square_x = [0, 1, 1, 0, 0]
    square_y = [0, 0, 1, 1, 0]
    ax.plot(square_x, square_y, linewidth=2)

    t_values = [i / 500 for i in range(501)]
    circle_x = t_values
    circle_y = [(1 - x * x) ** 0.5 for x in t_values]
    ax.plot(circle_x, circle_y, linewidth=2)

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal", adjustable="box")
    ax.legend(loc="lower left")

    title = ax.set_title("Monte Carlo π Estimation", fontsize=13)

    inside_points = []
    outside_points = []

    def update(frame: int):
        current_limit = min((frame + 1) * step, total_points)

        while len(inside_points) + len(outside_points) < current_limit:
            x, y, is_inside = classifications[len(inside_points) + len(outside_points)]
            if is_inside:
                inside_points.append((x, y))
            else:
                outside_points.append((x, y))

        inside_offsets = inside_points if inside_points else [[None, None]]
        outside_offsets = outside_points if outside_points else [[None, None]]

        inside_scatter.set_offsets(inside_offsets)
        outside_scatter.set_offsets(outside_offsets)

        current_inside = len(inside_points)
        current_total = len(inside_points) + len(outside_points)
        current_pi = 4 * current_inside / current_total if current_total else 0.0

        title.set_text(
            f"Monte Carlo π Estimation\n"
            f"points = {current_total}   estimated π = {current_pi:.6f}"
        )

        return inside_scatter, outside_scatter, title

    frames = math.ceil(total_points / step)

    anim = FuncAnimation(
        fig,
        update,
        frames=frames,
        interval=interval,
        blit=False,
        repeat=False
    )

    plt.tight_layout()
    plt.show()
    return anim


def plot_convergence_graph(result: dict) -> None:
    plt.figure(figsize=(9, 5))
    plt.plot(result["sample_sizes"], result["estimates"], label="Estimated π")
    plt.axhline(y=result["actual_pi"], linestyle="--", label="Actual π")
    plt.title("Monte Carlo π Convergence")
    plt.xlabel("Number of points")
    plt.ylabel("Value")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_error_graph(result: dict) -> None:
    plt.figure(figsize=(9, 5))
    plt.plot(result["sample_sizes"], result["errors"], label="Absolute Error")
    plt.title("Monte Carlo π Absolute Error")
    plt.xlabel("Number of points")
    plt.ylabel("|Estimated π - Actual π|")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_pi_comparison_graph() -> None:
    max_radius = 10000
    radii = list(range(1, max_radius + 1))

    rough_areas = [3.14 * (r ** 2) for r in radii]
    real_areas = [math.pi * (r ** 2) for r in radii]
    differences = [abs(real - rough) for real, rough in zip(real_areas, rough_areas)]
    relative_errors = [
        (abs(real - rough) / real) * 100 if real != 0 else 0.0
        for real, rough in zip(real_areas, rough_areas)
    ]

    sample_r = 10000
    area_314 = 3.14 * (sample_r ** 2)
    area_real = math.pi * (sample_r ** 2)
    diff = abs(area_real - area_314)
    percent_error = (diff / area_real) * 100

    plt.figure(figsize=(11, 5))
    plt.plot(radii, rough_areas, label="Using 3.14")
    plt.plot(radii, real_areas, label="Using real π")
    plt.title("Area Comparison: 3.14 vs Real π")
    plt.xlabel("Radius")
    plt.ylabel("Area")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(11, 5))
    plt.plot(radii, differences, label="Absolute difference")
    plt.title("Absolute Difference in Area")
    plt.xlabel("Radius")
    plt.ylabel("Difference")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(11, 5))
    plt.plot(radii, relative_errors, label="Percentage error")
    plt.title("Percentage Error When Using 3.14 Instead of Real π")
    plt.xlabel("Radius")
    plt.ylabel("Error (%)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()

    messagebox.showinfo(
        "Pi Comparison",
        (
            f"For radius r = {sample_r}:\n\n"
            f"Area using 3.14 = {area_314:,.6f}\n"
            f"Area using real π = {area_real:,.6f}\n"
            f"Absolute difference = {diff:,.6f}\n"
            f"Percentage error = {percent_error:.8f}%"
        )
    )


def open_pi_simulation_window() -> None:
    window = tk.Toplevel()
    window.withdraw()
    window.title("Monte Carlo Pi Estimation")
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
        text="Monte Carlo Pi Estimation",
        font=("Segoe UI", 26, "bold"),
        bg=CARD_COLOR,
        fg=PRIMARY_COLOR
    )
    title_label.pack(pady=(22, 8))

    subtitle_label = tk.Label(
        main_card,
        text="Estimate π by randomly generating points in a unit square and checking how many fall inside a quarter circle.",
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

    points_label = tk.Label(
        input_row,
        text="Number of points",
        font=("Segoe UI", 12, "bold"),
        bg=RESULT_BG,
        fg=TEXT_DARK
    )
    points_label.grid(row=0, column=0, padx=(0, 12), pady=8)

    points_entry = create_styled_entry(input_row, width=18)
    points_entry.grid(row=0, column=1, padx=(0, 10), pady=8, ipady=6)

    note_label = tk.Label(
        input_row,
        text="Suggested values: 1000, 5000, 10000, 50000",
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
    animation_holder = {"value": None}

    def display_result(text: str) -> None:
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, text)
        result_text.config(state="disabled")

    def run_estimation() -> None:
        try:
            num_points = parse_positive_integer(points_entry.get(), "Number of points")
            result = generate_pi_points(num_points)
            last_result["value"] = result
            display_result(build_result_text(result))
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))

    def show_animation() -> None:
        if last_result["value"] is None:
            messagebox.showerror("No Data", "Run the estimation first.")
            return
        animation_holder["value"] = animate_pi_simulation(last_result["value"])

    def show_convergence() -> None:
        if last_result["value"] is None:
            messagebox.showerror("No Data", "Run the estimation first.")
            return
        plot_convergence_graph(last_result["value"])

    def show_error_graph() -> None:
        if last_result["value"] is None:
            messagebox.showerror("No Data", "Run the estimation first.")
            return
        plot_error_graph(last_result["value"])

    def show_pi_comparison() -> None:
        plot_pi_comparison_graph()

    def clear_all() -> None:
        points_entry.delete(0, tk.END)
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.config(state="disabled")
        last_result["value"] = None
        animation_holder["value"] = None

    run_button = create_hover_button(
        button_frame,
        "Run Estimation",
        run_estimation,
        width=18,
        height=2
    )
    run_button.grid(row=0, column=0, padx=8, pady=6)

    animate_button = create_hover_button(
        button_frame,
        "Show Animation",
        show_animation,
        width=18,
        height=2
    )
    animate_button.grid(row=0, column=1, padx=8, pady=6)

    convergence_button = create_hover_button(
        button_frame,
        "Show Convergence",
        show_convergence,
        width=18,
        height=2
    )
    convergence_button.grid(row=0, column=2, padx=8, pady=6)

    error_button = create_hover_button(
        button_frame,
        "Show Error Graph",
        show_error_graph,
        width=18,
        height=2
    )
    error_button.grid(row=1, column=0, padx=8, pady=6)

    clear_button = create_hover_button(
        button_frame,
        "Clear",
        clear_all,
        width=18,
        height=2
    )
    clear_button.grid(row=1, column=1, padx=8, pady=6)

    comparison_button = create_hover_button(
        button_frame,
        "Pi Comparison",
        show_pi_comparison,
        width=18,
        height=2
    )
    comparison_button.grid(row=1, column=2, padx=8, pady=6)