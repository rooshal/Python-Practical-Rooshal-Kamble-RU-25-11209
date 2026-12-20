# Unit 1 - Q1.1: Menu-driven number toolkit
import math

def prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))

def factors(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    if n > 1: out.append(n)
    return out

while True:
    print("\\n1 Prime/factors  2 Armstrong/palindrome  3 GCD/LCM  4 Pyramid  0 Exit")
    try: c = int(input("Choice: "))
    except ValueError: print("Enter a number."); continue
    if c == 0: break
    try:
        if c == 1:
            n = int(input("Positive integer: "))
            if n < 1: raise ValueError
            print("Prime:", prime(n), "Factors:", factors(n))
        elif c == 2:
            n = int(input("Integer: ")); s = str(n)
            print("Armstrong:", n >= 0 and sum(int(x)**len(s) for x in s) == n)
            print("Palindrome:", s == s[::-1])
        elif c == 3:
            a, b = int(input("a: ")), int(input("b: "))
            g = math.gcd(a,b); print("GCD:",g,"LCM:",abs(a*b)//g if g else 0)
        elif c == 4:
            rows = int(input("Rows 1-20: "))
            if not 1 <= rows <= 20: raise ValueError
            for i in range(1, rows+1): print(*range(1,i+1))
        else: print("Invalid choice")
    except ValueError: print("Invalid input.")
