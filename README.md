# Probability & Combinatorics Lab

An interactive Python application for learning mathematics through **simulation**, **visualization**, and **chatbot-based explanation**.

This project combines combinatorics, probability, Pascal's Triangle, the Binomial Theorem, coin toss experiments, and Monte Carlo estimation of \(\pi\) in one educational desktop app.

---

## Features

- **Combinatorics Converter**
  - Compute combinations \(C(n,k)\)
  - Generate rows of Pascal's Triangle
  - Verify the identity
    \[
    \sum_{k=0}^{n} \binom{n}{k} = 2^n
    \]

- **Pascal & Binomial Visualizer**
  - Visualize Pascal's Triangle
  - Connect coefficients to the Binomial Theorem
  - Explore row sums and powers of 2

- **Coin Toss Simulation**
  - Simulate repeated coin tosses
  - Compare experimental and theoretical probability
  - Observe stabilization as trials increase

- **Monte Carlo Pi Estimation**
  - Estimate \(\pi\) using random points
  - Show inside/outside quarter-circle points
  - Display convergence and absolute error graphs
  - Compare calculations using **3.14** vs **real \(\pi\)**

- **Calculator Bot**
  - Quick built-in math assistant for project-related calculations

- **Theory Bot**
  - Explains the mathematical ideas behind the project
  - Covers \(\pi\), Monte Carlo method, precision, error, and applications

- **Help Section**
  - Provides guidance on using the modules and understanding the concepts

---

## Screenshots

> Create a folder named `images` in your project and place the screenshots there with the exact filenames used below.

### Monte Carlo Pi Simulation
![Monte Carlo Simulation](images/monte_carlo.png)

### Pascal Triangle Visualization
![Pascal Triangle](images/pascal_triangle.png)

### Coin Toss Simulation
![Coin Toss Simulation](images/coin_toss.png)

### Pi Convergence Graph
![Pi Convergence](images/convergence.png)

### Absolute Error Graph
![Absolute Error](images/error_graph.png)

### 3.14 vs Real Pi Comparison
![Pi Comparison](images/pi_comparison.png)

---

## Main Goal

The purpose of this project is to make important mathematical concepts easier to understand by combining:

- theory
- computation
- visualization
- experimentation
- interactive explanation

It is designed as an **educational mathematics app** rather than just a collection of separate scripts.

---

## Why Pi Accuracy Matters

One of the main ideas of the project is to show that even a small change in \(\pi\) can affect results.

For example:

- **3.14** may be enough for simple school-level calculations
- more accurate values are important in science, engineering, and large-scale computations

The project demonstrates this by comparing:

- area using **3.14**
- area using **real \(\pi\)**
- **absolute difference**
- **percentage error**

---

## Technologies Used

- **Python**
- **Tkinter** for the graphical user interface
- **Matplotlib** for plots and visualizations

---

## Project Structure

```bash
.
├── main.py
├── converter.py
├── proof_visualizer.py
├── simulation.py
├── pi_simulation.py
├── chatbot_calculator.py
├── chatbot_theory.py
├── help_window.py
├── README.md
└── images/
    ├── monte_carlo.png
    ├── pascal_triangle.png
    ├── coin_toss.png
    ├── convergence.png
    ├── error_graph.png
    └── pi_comparison.png
```

---

## How to Run

Make sure Python is installed.

Run the main file:

```bash
python main.py
```

---

## Notes

- This project was built as an educational and visual tool for understanding mathematical ideas.
- AI tools were used during development for support with debugging, structuring, explanation writing, and interface improvement.
- Final integration, testing, and adjustment were done for the project requirements.

---

## Future Improvements

Possible next steps for the project:

- cleaner modular structure
- better graph styling
- export/save results feature
- more simulations
- more chatbot commands
- improved animations

---

## Author

Created by **Tariel Giorgadze**.
