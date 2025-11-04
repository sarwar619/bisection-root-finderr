def f(x):
    # Define your function here. Example: f(x) = x^3 - x - 2
    return x**3 - x - 2

def bisection(a, b, tol):
    if f(a) * f(b) >= 0:
        print("Bisection method fails: f(a) and f(b) must have opposite signs.")
        return None

    mid = a
    while (b - a) / 2.0 > tol:
        mid = (a + b) / 2.0
        if f(mid) == 0:
            break
        elif f(a) * f(mid) < 0:
            b = mid
        else:
            a = mid
    return mid

# 🧑‍💻 Get input from the user
try:
    a = float(input("Enter the start of the interval (a): "))
    b = float(input("Enter the end of the interval (b): "))
    tol = float(input("Enter the tolerance (e.g., 0.0001): "))

    root = bisection(a, b, tol)
    if root is not None:
        print(f"Approximate root: {root}")
except ValueError:
    print("Please enter valid numbers.")