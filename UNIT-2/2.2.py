# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 2
# Question    : 2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0   # global variable


def count_operation():
    global total_operations
    total_operations += 1


# (a) Recursive functions
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def binary_search(numbers, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    if numbers[mid] > target:
        return binary_search(numbers, target, low, mid - 1)
    return binary_search(numbers, target, mid + 1, high)


# (b) Default arguments, keyword arguments and scope
def student_info(name, course="Python", semester=1):
    message = f"Name: {name}, Course: {course}, Semester: {semester}"  # local
    return message


def scope_demo():
    total_operations = 100   # local variable, does not change the global one
    print("Local total_operations :", total_operations)


# (c) Data transformation pipeline
def pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    print("Without negatives :", cleaned)
    print("Even numbers      :", evens)
    print(f"After {discount}% discount:", discounted)
    print("Squares of evens  :", squared)


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_list():
    while True:
        try:
            return [int(x) for x in input("Enter integers separated by spaces: ").split()]
        except ValueError:
            print("Only integers are allowed.")


while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci sequence")
    print("2. Factorial")
    print("3. Recursive list sum and binary search")
    print("4. Default/keyword arguments and scope")
    print("5. Data pipeline")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ").strip()

    if choice == "1":
        n = read_int("How many terms (1-30)? ")
        if 1 <= n <= 30:
            print([fibonacci(i) for i in range(n)])
            count_operation()
        else:
            print("Enter a value from 1 to 30.")

    elif choice == "2":
        n = read_int("Enter a number (0-500): ")
        if 0 <= n <= 500:
            print("Factorial:", factorial(n))
            count_operation()
        else:
            print("Enter a value from 0 to 500.")

    elif choice == "3":
        numbers = read_list()
        print("Sum:", recursive_sum(numbers))
        ordered = sorted(numbers)
        target = read_int("Enter number to search: ")
        position = binary_search(ordered, target, 0, len(ordered) - 1)
        print("Sorted list:", ordered)
        print("Found at index" if position != -1 else "Not found",
              position if position != -1 else "")
        count_operation()

    elif choice == "4":
        name = input("Enter your name: ")
        print(student_info(name))                               # default arguments
        print(student_info(semester=3, name=name, course="AI")) # keyword arguments
        scope_demo()
        count_operation()
        print("Global total_operations:", total_operations)

    elif choice == "5":
        pipeline(read_list())
        count_operation()

    elif choice == "6":
        print("Total operations executed:", total_operations)
        break

    else:
        print("Invalid choice.")