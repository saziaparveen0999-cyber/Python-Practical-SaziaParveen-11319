# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

from math import gcd


def read_int(prompt, min_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if min_value is not None and value < min_value:
            print(f"  Number must be >= {min_value}.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def option_prime():
    n = read_int("Enter a number (>= 2): ", 2)
    print(f"Prime factors of {n}: {prime_factors(n)}")
    print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def option_armstrong_palindrome():
    n = read_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"{n} is {'an' if total == n else 'NOT an'} Armstrong number.")
    print(f"{n} is {'a' if digits == digits[::-1] else 'NOT a'} Palindrome.")


def option_gcd_lcm():
    a = read_int("Enter first number (>= 1): ", 1)
    b = read_int("Enter second number (>= 1): ", 1)
    g = gcd(a, b)
    l = (a * b) // g
    print(f"GCD({a}, {b}) = {g}")
    print(f"LCM({a}, {b}) = {l}")


def option_pyramid():
    rows = read_int("Enter number of rows (>= 1): ", 1)
    for i in range(1, rows + 1):
        line = " " * (rows - i)
        for j in range(1, i + 1):
            line += str(j)
        for j in range(i - 1, 0, -1):
            line += str(j)
        print(line)


def option_future():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. Future option (placeholder)")
        print("6. Exit")
        choice = input("Enter choice: ").strip()

        if not choice.isdigit() or not (1 <= int(choice) <= 6):
            print("Invalid choice! Try again.")
            continue

        choice = int(choice)
        if choice == 1:
            option_prime()
        elif choice == 2:
            option_armstrong_palindrome()
        elif choice == 3:
            option_gcd_lcm()
        elif choice == 4:
            option_pyramid()
        elif choice == 5:
            option_future()
            print("This option is coming soon.")
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()