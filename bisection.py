"""
Bisection Method - Numerical Analysis
Team 1

A simple implementation of the bisection root-finding method.
The function is entered as a Python expression in x.
"""

import math


def evaluate_function(expression, x):
    """Safely evaluate a mathematical expression in x."""
    allowed = {
        "x": x,
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "sqrt": math.sqrt,
        "pi": math.pi, "e": math.e,
        "abs": abs
    }
    return eval(expression, {"__builtins__": {}}, allowed)


def bisection(expression, a, b, tolerance=1e-6, max_iterations=100):
    """
    Find a root of f(x)=0 on [a,b] using the bisection method.

    Returns:
        root: approximate root
        history: list of iteration dictionaries
    """
    if tolerance <= 0:
        raise ValueError("Tolerance must be positive.")
    if max_iterations <= 0:
        raise ValueError("Maximum iterations must be positive.")
    if a >= b:
        raise ValueError("The lower bound a must be less than b.")

    fa = evaluate_function(expression, a)
    fb = evaluate_function(expression, b)

    if fa == 0:
        return a, []
    if fb == 0:
        return b, []
    if fa * fb > 0:
        raise ValueError(
            "Invalid interval: f(a) and f(b) must have opposite signs."
        )

    history = []
    previous_c = None

    for iteration in range(1, max_iterations + 1):
        c = (a + b) / 2.0
        fc = evaluate_function(expression, c)

        approximate_error = (
            abs(c - previous_c) if previous_c is not None else None
        )

        history.append({
            "iteration": iteration,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "approx_error": approximate_error
        })

        if fc == 0 or (b - a) / 2.0 < tolerance:
            return c, history

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

        previous_c = c

    return c, history


def main():
    print("=" * 58)
    print("             BISECTION METHOD - TEAM 1")
    print("=" * 58)
    print("Example: x**3 - x - 2")
    expression = input("Enter f(x): ").strip() or "x**3 - x - 2"
    a = float(input("Enter lower bound a: ") or "1")
    b = float(input("Enter upper bound b: ") or "2")
    tolerance = float(input("Enter tolerance: ") or "0.000001")

    try:
        root, history = bisection(expression, a, b, tolerance)
        print("\nIteration Table")
        print("-" * 90)
        print(f"{'n':>3} {'a':>14} {'b':>14} {'c':>14} {'f(c)':>16} {'Error':>16}")
        print("-" * 90)
        for row in history:
            err = "-" if row["approx_error"] is None else f'{row["approx_error"]:.8e}'
            print(
                f'{row["iteration"]:>3} '
                f'{row["a"]:>14.8f} {row["b"]:>14.8f} '
                f'{row["c"]:>14.8f} {row["f(c)"]:>16.8e} {err:>16}'
            )
        print("-" * 90)
        print(f"\nApproximate root = {root:.10f}")
        print(f"Number of iterations = {len(history)}")
        print(f"f(root) = {evaluate_function(expression, root):.10e}")
    except (ValueError, SyntaxError, NameError, ZeroDivisionError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
