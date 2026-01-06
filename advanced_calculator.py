import os
import time


def clear_screen():
    os.system("cls||clear")


def get_numbers():
    """
    Accepts space-separated numbers.
    Negative values ARE allowed because operations like +, -, *, / support them.
    """
    try:
        return list(map(float, input("Enter numbers separated by space (negatives allowed): ").split()))
    except ValueError:
        print("❌ Error: Please enter only numeric values.")
        return None


def addition():
    nums = get_numbers()
    if nums:
        return sum(nums)


def subtraction():
    try:
        a = float(input("Enter first number (negative allowed): "))
        b = float(input("Enter second number (negative allowed): "))
        return a - b
    except ValueError:
        return "❌ Error: Subtraction needs numeric values."


def multiplication():
    nums = get_numbers()
    if nums:
        result = 1
        for n in nums:
            result *= n
        return result


def division():
    try:
        a = float(input("Enter dividend (negative allowed): "))
        b = float(input("Enter divisor (negative allowed, except 0): "))
        if b == 0:
            return "❌ Error: Division by zero is undefined in mathematics."
        return a / b
    except ValueError:
        return "❌ Error: Division needs numeric values."


def average():
    nums = get_numbers()
    if nums:
        return sum(nums) / len(nums)


def factorial():
    """
    Factorial is defined ONLY for non-negative integers.
    Example:
        5! = 5×4×3×2×1
        0! = 1
    Negative factorials do NOT exist in basic mathematics.
    """
    try:
        n = int(input("Enter a non-negative integer for factorial: "))
        if n < 0:
            return (
                "❌ Error: Factorial of a negative number is undefined.\n"
                "ℹ️ Reason: Factorial represents repeated multiplication of positive integers."
            )
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result
    except ValueError:
        return "❌ Error: Factorial only accepts whole numbers."


def complex_arithmetic():
    """
    Complex numbers support negative real and imaginary parts.
    Example: -2+3j, -1-4j
    """
    try:
        a = complex(input("Enter first complex number (e.g. -2+3j): "))
        b = complex(input("Enter second complex number (e.g. 1-4j): "))
    except ValueError:
        return "❌ Error: Invalid complex number format."

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose operation: ")

    if choice == "1":
        return a + b
    elif choice == "2":
        return a - b
    elif choice == "3":
        return a * b
    elif choice == "4":
        if b == 0:
            return "❌ Error: Complex division by zero is undefined."
        return a / b
    else:
        return "❌ Error: Invalid choice."


def factorial_value(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def binomial():
    """
    Binomial coefficient formula:
        nCk = n! / (k! (n-k)!)

    This formula only works for:
        n ≥ 0, k ≥ 0 and k ≤ n
    Negative values break the factorial definition.
    """
    try:
        n = int(input("Enter n (non-negative integer): "))
        k = int(input("Enter k (non-negative integer): "))

        if n < 0 or k < 0:
            return (
                "❌ Error: Binomial coefficient is undefined for negative values.\n"
                "ℹ️ Reason: It relies on factorials, which are undefined for negatives."
            )

        if k > n:
            return (
                "❌ Error: k cannot be greater than n.\n"
                "ℹ️ Reason: You cannot choose more items than available."
            )

        return factorial_value(n) // (factorial_value(k) * factorial_value(n - k))

    except ValueError:
        return "❌ Error: Binomial inputs must be integers."


# ---------------- MAIN PROGRAM ---------------- #

while True:
    clear_screen()
    print("===== PYTHON CALCULATOR (WITH MATH EXPLANATIONS) =====")
    print("1. Addition (negatives allowed)")
    print("2. Subtraction (negatives allowed)")
    print("3. Multiplication (negatives allowed)")
    print("4. Division (negatives allowed except 0)")
    print("5. Average (negatives allowed)")
    print("6. Factorial (NO negatives)")
    print("7. Complex Arithmetic (negatives allowed)")
    print("8. Binomial Coefficient (NO negatives)")
    print("-1. Exit")

    choice = input("Enter your choice: ")

    if choice == "-1":
        print("✅ Thank you for using the calculator!")
        break

    operations = {
        "1": addition,
        "2": subtraction,
        "3": multiplication,
        "4": division,
        "5": average,
        "6": factorial,
        "7": complex_arithmetic,
        "8": binomial,
    }

    result = operations.get(choice, lambda: "❌ Invalid menu choice.")()
    print("\nResult:")
    print(result)
    time.sleep(3)
