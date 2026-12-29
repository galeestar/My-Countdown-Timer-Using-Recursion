import time
from functools import lru_cache
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Countdown Timer & Recursion Challenge",
    page_icon="🚀",
    layout="centered"
)

# ==========================================
# CORE LOGIC CLASS
# ==========================================
class CountdownChallenge:
    def __init__(self):
        self.max_safe_limit = 900

    # 1. Recursive Countdown (Updates a live UI placeholder)
    def countdown(self, number, delay, placeholder):
        if number == 0:
            placeholder.success("🚀 TIME'S UP!")
            return
        placeholder.info(f"⏳ Countdown: **{number}**")
        time.sleep(delay)
        self.countdown(number - 1, delay, placeholder)

    # 2. Recursive Count Up
    def count_up(self, current, target, log_list):
        if current > target:
            log_list.append("✅ Count-up completed!")
            return
        log_list.append(f"Count Up: {current}")
        self.count_up(current + 1, target, log_list)

    # 3. Visualize Recursive Call Stack
    def recursion_visualizer(self, number, depth=0, logs=None):
        if logs is None:
            logs = []
        indent = "    " * depth
        logs.append(f"{indent}CALL   -> recursion({number})")

        if number == 0:
            logs.append(f"{indent}BASE CASE REACHED")
            return 0, logs

        result, logs = self.recursion_visualizer(number - 1, depth + 1, logs)
        logs.append(f"{indent}RETURN <- recursion({number})")
        return result + number, logs

    # 4. Recursive Factorial
    def factorial(self, number, depth=0, logs=None):
        if logs is None:
            logs = []
        indent = "    " * depth
        logs.append(f"{indent}Calculating {number}!")

        if number == 0 or number == 1:
            logs.append(f"{indent}Base case: return 1")
            return 1, logs

        prev_result, logs = self.factorial(number - 1, depth + 1, logs)
        result = number * prev_result
        logs.append(f"{indent}Returning {number} * {prev_result} = {result}")
        return result, logs

    # 5. Recursive Fibonacci with Memoization
    @lru_cache(maxsize=None)
    def fibonacci(self, number):
        if number <= 1:
            return number
        return self.fibonacci(number - 1) + self.fibonacci(number - 2)

    # 6. Recursive Sum of Digits
    def sum_digits(self, number):
        number = abs(number)
        if number < 10:
            return number
        return number % 10 + self.sum_digits(number // 10)

    # 7. Recursive Power Calculation
    def power(self, base, exponent):
        if exponent == 0:
            return 1
        if exponent == 1:
            return base
        half = self.power(base, exponent // 2)
        if exponent % 2 == 0:
            return half * half
        return base * half * half

    # 8. Safe Recursion Demonstration
    def safe_recursion(self, number, depth=0):
        if number <= 0:
            return 0, "Base case reached safely!"
        if depth >= self.max_safe_limit:
            return 0, "⚠️ Safety limit (900) reached!"
        calls, status = self.safe_recursion(number - 1, depth + 1)
        return 1 + calls, status

    # 9. Iterative Fibonacci for Performance Comparison
    def fibonacci_iterative(self, number):
        a, b = 0, 1
        for _ in range(number):
            a, b = b, a + b
        return a


# Initialize class in session state so lru_cache persists across interactions
if "challenge" not in st.session_state:
    st.session_state.challenge = CountdownChallenge()

app = st.session_state.challenge

# ==========================================
# STREAMLIT UI & NAVIGATION
# ==========================================
st.title("🚀 Countdown & Recursion Lab")
st.markdown("Explore recursion concepts interactively.")

menu_options = [
    "1. Recursive Countdown",
    "2. Recursive Count Up",
    "3. Visualize Recursive Call Stack",
    "4. Calculate Factorial",
    "5. Fibonacci Sequence",
    "6. Sum of Digits",
    "7. Recursive Power Calculator",
    "8. Safe Recursion Test",
    "9. Performance Comparison",
]

choice = st.sidebar.selectbox("Choose a Challenge:", menu_options)
st.divider()

# --- 1. RECURSIVE COUNTDOWN ---
if choice == "1. Recursive Countdown":
    st.subheader("⏱️ Recursive Countdown")
    col1, col2 = st.columns(2)
    number = col1.number_input("Start Number", min_value=0, max_value=900, value=5)
    delay = col2.number_input("Delay (seconds)", min_value=0.0, max_value=5.0, value=0.5, step=0.1)

    if st.button("Start Countdown", type="primary"):
        timer_display = st.empty()
        app.countdown(int(number), float(delay), timer_display)

# --- 2. RECURSIVE COUNT UP ---
elif choice == "2. Recursive Count Up":
    st.subheader("📈 Recursive Count Up")
    target = st.number_input("Target Number", min_value=0, max_value=900, value=10)

    if st.button("Count Up", type="primary"):
        logs = []
        app.count_up(0, int(target), logs)
        st.code("\n".join(logs), language="text")

# --- 3. VISUALIZE CALL STACK ---
elif choice == "3. Visualize Recursive Call Stack":
    st.subheader("📚 Visualize Recursive Call Stack")
    number = st.slider("Recursion Depth", min_value=0, max_value=25, value=5)

    if st.button("Visualize Stack", type="primary"):
        total_sum, logs = app.recursion_visualizer(int(number))
        st.success(f"Final Returned Sum: **{total_sum}**")
        st.code("\n".join(logs), language="text")

# --- 4. FACTORIAL ---
elif choice == "4. Calculate Factorial":
    st.subheader("❗ Recursive Factorial")
    number = st.number_input("Enter Number (0-100)", min_value=0, max_value=100, value=5)

    if st.button("Calculate Factorial", type="primary"):
        result, logs = app.factorial(int(number))
        st.success(f"**{number}! = {result}**")
        with st.expander("View Step-by-Step Recursion Trace", expanded=True):
            st.code("\n".join(logs), language="text")

# --- 5. FIBONACCI ---
elif choice == "5. Fibonacci Sequence":
    st.subheader("🐚 Memoized Fibonacci Sequence")
    number = st.number_input("Fibonacci Position (0-900)", min_value=0, max_value=900, value=10)

    if st.button("Calculate Fibonacci", type="primary"):
        result = app.fibonacci(int(number))
        st.metric(label=f"Fibonacci({number})", value=str(result))

# --- 6. SUM OF DIGITS ---
elif choice == "6. Sum of Digits":
    st.subheader("🔢 Recursive Sum of Digits")
    number = st.number_input("Enter an Integer", value=12345, step=1)

    if st.button("Sum Digits", type="primary"):
        result = app.sum_digits(int(number))
        st.success(f"Sum of digits in `{number}` is **{result}**")

# --- 7. POWER CALCULATOR ---
elif choice == "7. Recursive Power Calculator":
    st.subheader("⚡ Fast Recursive Power ($O(\log n)$)")
    col1, col2 = st.columns(2)
    base = col1.number_input("Base", value=2, step=1)
    exponent = col2.number_input("Exponent (0-900)", min_value=0, max_value=900, value=10)

    if st.button("Calculate Power", type="primary"):
        result = app.power(int(base), int(exponent))
        st.success(f"**{base}^{exponent} = {result}**")

# --- 8. SAFE RECURSION TEST ---
elif choice == "8. Safe Recursion Test":
    st.subheader("🛡️ Safe Recursion Limit Test")
    st.caption(f"Configured safety stop limit: `{app.max_safe_limit}` calls")
    number = st.number_input("Requested Recursion Depth", min_value=0, max_value=1500, value=950)

    if st.button("Run Safety Test", type="primary"):
        calls, status = app.safe_recursion(int(number))
        if "Safety limit" in status:
            st.warning(status)
        else:
            st.success(status)
        st.metric("Completed Recursive Calls", calls)

# --- 9. PERFORMANCE COMPARISON ---
elif choice == "9. Performance Comparison":
    st.subheader("🏎️ Recursive (Memoized) vs. Iterative Fibonacci")
    number = st.number_input("Fibonacci Position (0-900)", min_value=0, max_value=900, value=500)

    if st.button("Run Benchmark", type="primary"):
        # Clear cache to measure cold recursive execution fairly
        app.fibonacci.cache_clear()

        start_rec = time.perf_counter()
        rec_res = app.fibonacci(int(number))
        rec_time = time.perf_counter() - start_rec

        start_iter = time.perf_counter()
        iter_res = app.fibonacci_iterative(int(number))
        iter_time = time.perf_counter() - start_iter

        col1, col2 = st.columns(2)
        col1.metric("Recursive Time", f"{rec_time:.8f} s")
        col2.metric("Iterative Time", f"{iter_time:.8f} s")

        st.text_area("Calculated Result", value=str(rec_res), height=100)
