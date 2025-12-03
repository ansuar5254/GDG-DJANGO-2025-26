n = int(input())
factorial = 1
if n == 0 or n ==1:
    print(f"{n}! = {1}")
else:
    for i in range(n,1,-1):
        factorial *= i
    print(f"{n}! = {factorial}")
