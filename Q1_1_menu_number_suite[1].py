# Name: Rooshal Kamble | Roll No: RU-25-11209 | Unit: 1 | Question: 1.1
# Menu-driven number theory and numeric pyramid program.

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, divisor = [], 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

def armstrong(n):
    digits = str(abs(n))
    return n >= 0 and sum(int(d) ** len(digits) for d in digits) == n

def palindrome(n):
    s = str(n)
    return s == s[::-1]

def pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

while True:
    print("\\n1.Prime factors & prime check  2.Armstrong & palindrome")
    print("3.GCD & LCM  4.Numeric pyramid  5.Future option  0.Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid integer.")
        continue

    if choice == 0:
        print("Exiting.")
        break
    elif choice == 1:
        try:
            n = int(input("Enter a positive integer: "))
            if n < 1:
                raise ValueError
        except ValueError:
            print("Invalid positive integer.")
            continue
        print("Prime:", prime_check(n))
        print("Prime factors:", prime_factors(n))
    elif choice == 2:
        try:
            n = int(input("Enter an integer: "))
        except ValueError:
            print("Invalid integer.")
            continue
        print("Armstrong:", armstrong(n))
        print("Palindrome:", palindrome(n))
    elif choice == 3:
        try:
            a, b = int(input("First integer: ")), int(input("Second integer: "))
        except ValueError:
            print("Invalid integer.")
            continue
        g = math.gcd(a, b)
        l = abs(a * b) // g if g else 0
        print("GCD:", g, "LCM:", l)
    elif choice == 4:
        try:
            rows = int(input("Number of rows (1-20): "))
            if not 1 <= rows <= 20:
                raise ValueError
        except ValueError:
            print("Enter rows from 1 to 20.")
            continue
        pyramid(rows)
    elif choice == 5:
        pass  # Reserved for a future feature.
        print("This option will be added in a future version.")
    else:
        print("Unknown choice.")
