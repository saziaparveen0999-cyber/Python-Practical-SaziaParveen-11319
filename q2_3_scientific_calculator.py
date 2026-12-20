# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

history = []


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""
    pass


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return math.pow(a, b)


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def logarithm(a):
    return math.log(a)


def trig(func_name, degrees):
    return getattr(math, func_name)(math.radians(degrees))


def get_float(prompt):
    return float(input(prompt))


def calculate(choice):
    status = "OK"
    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = get_float("Enter first number : ")
            b = get_float("Enter second number: ")
            ops = {"1": ("+", add), "2": ("-", subtract), "3": ("*", multiply),
                   "4": ("/", divide), "5": ("^", power)}
            symbol, func = ops[choice]
            result = func(a, b)
            expression = f"{a} {symbol} {b}"
        elif choice == "6":
            a = get_float("Enter number: ")
            result = square_root(a)
            expression = f"sqrt({a})"
        elif choice == "7":
            a = get_float("Enter number: ")
            result = logarithm(a)
            expression = f"ln({a})"
        elif choice in {"8", "9", "10"}:
            name = {"8": "sin", "9": "cos", "10": "tan"}[choice]
            a = get_float("Enter angle in degrees: ")
            result = trig(name, a)
            expression = f"{name}({a} deg)"
        else:
            print("Invalid menu choice.")
            status = "Invalid choice"
            return
    except ValueError as e:
        status = "ValueError"
        print("Error: invalid input or math domain error ->", e)
    except ZeroDivisionError:
        status = "ZeroDivisionError"
        print("Error: division by zero is not allowed.")
    except OverflowError:
        status = "OverflowError"
        print("Error: result is too large to compute.")
    except NegativeSqrtError as e:
        status = "NegativeSqrtError"
        print("Error:", e)
    else:
        print(f"Result: {expression} = {result:.6g}")
        history.append({"expression": expression, "result": result})
    finally:
        print(f"[Audit] Status: {status} | Valid calculations so far: {len(history)}")


def show_history():
    if not history:
        print("No calculations yet.")
        return
    print("\n--- Calculation History ---")
    for i, record in enumerate(history, start=1):
        print(f"{i}. {record['expression']} = {record['result']:.6g}")


def main():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print(" 1. Add          2. Subtract     3. Multiply")
        print(" 4. Divide       5. Power        6. Square root")
        print(" 7. Logarithm    8. sin          9. cos")
        print("10. tan         11. History     12. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "12":
            print("Goodbye!")
            break
        elif choice == "11":
            show_history()
        else:
            calculate(choice)


if __name__ == "__main__":
    main()
