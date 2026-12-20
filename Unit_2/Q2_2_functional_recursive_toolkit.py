# Unit 2 - Q2.2: Recursion and functional tools
def factorial(n):
    if n < 0: raise ValueError("Use non-negative n")
    return 1 if n < 2 else n * factorial(n-1)
def fibonacci(n):
    if n < 0: raise ValueError("Use non-negative n")
    return n if n < 2 else fibonacci(n-1)+fibonacci(n-2)
def recursive_sum(a):
    return 0 if not a else a[0]+recursive_sum(a[1:])
def binary_search(a, x, lo=0, hi=None):
    if hi is None: hi=len(a)-1
    if lo>hi: return -1
    mid=(lo+hi)//2
    if a[mid]==x: return mid
    return binary_search(a,x,lo,mid-1) if x<a[mid] else binary_search(a,x,mid+1,hi)
nums=list(map(int,input("Enter integers separated by spaces: ").split()))
print("Factorial of first number:",factorial(nums[0]))
print("Fibonacci terms:",[fibonacci(i) for i in range(min(nums[0],15))])
print("Recursive sum:",recursive_sum(nums))
ordered=sorted(nums); target=int(input("Search value: "))
print("Sorted:",ordered,"Index:",binary_search(ordered,target))
print("Squares:",list(map(lambda x:x*x,nums)))
print("Even numbers:",list(filter(lambda x:x%2==0,nums)))
