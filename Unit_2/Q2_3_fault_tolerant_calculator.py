# Unit 2 - Q2.3: Exception-handling calculator
import math
class NegativeSquareRootError(Exception): pass
history=[]
while True:
    op=input("Operation (+,-,*,/,**,sqrt,log,sin,history,exit): ").lower()
    if op=="exit": break
    if op=="history":
        print("\\n".join(history) or "No calculations"); continue
    try:
        a=float(input("First value: "))
        if op in ("+","-","*","/","**"):
            b=float(input("Second value: "))
            result={"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,
                    "/":lambda:a/b,"**":lambda:a**b}[op]()
        elif op=="sqrt":
            if a<0: raise NegativeSquareRootError("Negative square root is not allowed")
            result=math.sqrt(a)
        elif op=="log": result=math.log(a)
        elif op=="sin": result=math.sin(math.radians(a))
        else: raise ValueError("Unknown operation")
        line=f"{op}({a}) = {result}"; history.append(line); print(line)
    except ZeroDivisionError: print("Cannot divide by zero.")
    except (ValueError,NegativeSquareRootError,OverflowError) as e: print("Error:",e)
    finally: print("Calculation attempt finished.")
