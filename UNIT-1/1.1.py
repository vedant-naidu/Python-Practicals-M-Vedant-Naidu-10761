# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 1
# Question    : 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_number(prompt):
    """Keep asking until a positive whole number is entered."""
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and int(text) > 0:   # validation
            return int(text)                     # explicit type casting
        print("Invalid input. Enter a positive whole number.")


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors and prime check")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid pattern")
    print("5. Future option")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ").strip()

    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Invalid choice. Please try again.")
        continue

    if choice == "1":
        num = read_number("Enter a number: ")
        temp = num
        divisor = 2
        factors = []
        while temp > 1:
            if temp % divisor == 0:
                factors.append(divisor)
                temp //= divisor
            else:
                divisor += 1
        print("Prime factors:", factors if factors else "None")
        if len(factors) == 1:
            print(num, "is a prime number.")
        else:
            print(num, "is not a prime number.")

    elif choice == "2":
        num = read_number("Enter a number: ")
        digits = str(num)
        total = 0
        for digit in digits:
            total += int(digit) ** len(digits)
        if total == num:
            print(num, "is an Armstrong number.")
        else:
            print(num, "is not an Armstrong number.")
        if digits == digits[::-1]:
            print(num, "is a palindrome.")
        else:
            print(num, "is not a palindrome.")

    elif choice == "3":
        first = read_number("Enter first number: ")
        second = read_number("Enter second number: ")
        a, b = first, second
        while b != 0:
            a, b = b, a % b
        gcd = a
        lcm = (first * second) // gcd
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == "4":
        rows = read_number("Enter number of rows (1-9): ")
        if rows > 9:
            print("Please enter a value from 1 to 9.")
            continue
        for i in range(1, rows + 1):
            for space in range(rows - i):
                print(" ", end=" ")
            for j in range(1, i + 1):
                print(j, end=" ")
            for j in range(i - 1, 0, -1):
                print(j, end=" ")
            print()

    elif choice == "5":
        pass  # placeholder for a future option
        print("This option will be added in the future.")

    else:
        print("Exiting program. Goodbye!")
        break