# Name: Ansh Tiwari
# ERP ID: RU-25-10235
# Unit: 2
# Question Number: 2.3

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


class NonPositiveLogError(Exception):
    """Raised when logarithm of zero or a negative number is requested."""


history = []
attempts = 0


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b


def div(a, b):
    return a / b


def power(a, b):
    return math.pow(a, b)


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError(f"Cannot take square root of negative number {a}")
    return math.sqrt(a)


def log(a):
    if a <= 0:
        raise NonPositiveLogError(f"Logarithm undefined for {a}")
    return math.log(a)


def sin(a): return round(math.sin(math.radians(a)), 10)
def cos(a): return round(math.cos(math.radians(a)), 10)
def tan(a): return round(math.tan(math.radians(a)), 10)


BINARY = {"1": ("Add", add, "+"), "2": ("Subtract", sub, "-"), "3": ("Multiply", mul, "*"),
          "4": ("Divide", div, "/"), "5": ("Power", power, "^")}
UNARY = {"6": ("Square root", sqrt), "7": ("Natural log", log),
         "8": ("sin (degrees)", sin), "9": ("cos (degrees)", cos), "10": ("tan (degrees)", tan)}


def read_float(prompt):
    return float(input(prompt))


def calculate(choice):
    global attempts
    attempts += 1
    ok = False
    try:
        if choice in BINARY:
            name, func, sym = BINARY[choice]
            a = read_float("Enter first number: ")
            b = read_float("Enter second number: ")
            result = func(a, b)
            record = f"{a} {sym} {b} = {result}"
        else:
            name, func = UNARY[choice]
            a = read_float("Enter number: ")
            result = func(a)
            record = f"{name}({a}) = {result}"
    except ValueError as e:
        print(f"  ValueError: invalid number or math domain error ({e})")
    except ZeroDivisionError:
        print("  ZeroDivisionError: division by zero is not allowed.")
    except OverflowError:
        print("  OverflowError: result is too large.")
    except (NegativeSqrtError, NonPositiveLogError) as e:
        print(f"  Custom error: {e}")
    else:
        ok = True
        print(f"  Result: {result}")
        history.append({"operation": name, "expression": record})
    finally:
        status = "OK" if ok else "FAILED"
        print(f"  [AUDIT] attempt #{attempts} -> {status} | valid so far: {len(history)}")


def show_history():
    if not history:
        print("  No valid calculations yet.")
    for i, h in enumerate(history, 1):
        print(f"  {i}. {h['operation']:<14} {h['expression']}")


def main():
    while True:
        print("\n=== SCIENTIFIC CALCULATOR ===")
        for k, (n, *_rest) in BINARY.items():
            print(f"{k:>2}. {n}")
        for k, (n, _f) in UNARY.items():
            print(f"{k:>2}. {n}")
        print("11. Show history\n 0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Exiting. Total valid calculations:", len(history))
            break
        elif choice == "11":
            show_history()
        elif choice in BINARY or choice in UNARY:
            calculate(choice)
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
