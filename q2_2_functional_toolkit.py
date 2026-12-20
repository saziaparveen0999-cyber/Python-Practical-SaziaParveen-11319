# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0     # global variable tracking total operations


def track():
    global operations_count
    operations_count += 1


def fibonacci(n):
    track()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst):
    track()
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"
    return local_msg


def scope_demo():
    x = "local x"
    print("Inside function :", x)
    print("Global operations_count seen inside function:", operations_count)


def pipeline(numbers):
    track()
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.9, 2), non_negative))
    squared = list(map(lambda x: x ** 2, evens))
    print("Original         :", numbers)
    print("Negatives removed:", non_negative)
    print("Evens            :", evens)
    print("10% discounted   :", discounted)
    print("Evens squared    :", squared)


def read_numbers():
    while True:
        raw = input("Enter numbers separated by spaces: ").split()
        try:
            return [int(x) for x in raw]
        except ValueError:
            print("Please enter integers only.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid number.")


def main():
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Fibonacci (recursive)")
        print("2. Factorial (recursive)")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default / keyword arguments demo")
        print("6. Local vs global scope demo")
        print("7. Lambda / filter / map pipeline")
        print("8. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            n = read_int("Enter n (>= 0): ")
            if n < 0:
                print("n must be non-negative.")
            else:
                print("Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
        elif choice == "2":
            n = read_int("Enter n (>= 0): ")
            print(f"{n}! = {factorial(n)}" if n >= 0 else "n must be non-negative.")
        elif choice == "3":
            print("Sum =", recursive_sum(read_numbers()))
        elif choice == "4":
            lst = sorted(read_numbers())
            target = read_int("Enter target value: ")
            idx = binary_search(lst, target)
            print("Sorted list:", lst)
            print(f"Found at index {idx}" if idx != -1 else "Target not found.")
        elif choice == "5":
            print(greet("Asha"))
            print(greet("Ravi", "Good morning"))
            print(greet(punctuation=".", name="Meera", greeting="Welcome"))
        elif choice == "6":
            scope_demo()
        elif choice == "7":
            pipeline(read_numbers())
        elif choice == "8":
            print(f"Total operations executed: {operations_count}")
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()