import math
def factorial(num):
    count = 1
    for x in range(num,0,-1):
        count *= x
    return count

def numbers(n,x):
    if n == 0:
        return 1
    else:
        return (x**n) / factorial(n)

def main(x:float):
    num_1 = (math.e)**x
    num_2 = 0
    n = 0
    while True:
        num_2 += numbers(n,x)
        n += 1
        if abs(num_1-num_2) < 1e-10:
            break
    print(num_2)

main(0.5)