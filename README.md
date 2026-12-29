# 🚀 Countdown & Recursion Lab

An interactive web application built with **Python** and **Streamlit** to explore, visualize, and benchmark recursive algorithms. Originally designed as a terminal-based challenge, this app provides a clean visual interface for understanding call stacks, base cases, memoization, and algorithm performance.

## ✨ Features

* **⏱️ Recursive Countdown:** Live, real-time countdown timer with configurable delay intervals.
* **📈 Recursive Count Up:** Step-by-step recursive counting from `0` to a target number.
* **📚 Call Stack Visualizer:** Visualizes `CALL` and `RETURN` frames with indentation to show how recursion unwinds.
* **❗ Recursive Factorial:** Computes factorials (`n!`) with an expandable execution trace.
* **🐚 Memoized Fibonacci:** Uses Python's `@lru_cache` to compute large Fibonacci numbers without redundant calls.
* **🔢 Sum of Digits:** Recursively breaks down any integer to sum its individual digits.
* **⚡ Fast Power Calculator:** Computes \(base^{exponent}\) in \(O(\log n)\) time using divide-and-conquer recursion.
* **🛡️ Safe Recursion Test:** Demonstrates custom depth guards (`max_safe_limit = 900`) to prevent `RecursionError` crashes.
* **🏎️ Performance Benchmark:** Compares the execution speed of memoized recursive Fibonacci against an iterative approach.

## 🛠️ Installation & Local Setup

1. **Clone or download** this repository to your local machine.
2. **Navigate** to the project directory:
   ```bash
   cd recursion-lab
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
5. Open the local URL shown in your terminal (usually `http://localhost:8501`) in your browser.

## 📂 Project Structure

```text
recursion-lab/
├── app.py              # Main Streamlit web application
├── requirements.txt    # Python dependencies (streamlit)
└── README.md           # Project documentation
```

## 🧠 Concepts Covered

* Base cases vs. recursive steps
* Call stack frames and stack depth limits
* Memoization (`functools.lru_cache`)
* Divide-and-conquer optimization ($O(\log n)$)
* Time complexity comparison (Recursion vs. Iteration)
