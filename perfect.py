import math
def is_perfect(n):
    if n < 2:
        return False
    # Check for factors and their sum
    factor_sum = 1
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            factor_sum += i
            if i != n // i:
                factor_sum += n // i
    return factor_sum == n
c=1
while True:
    if is_perfect(c):
        print(c)
    c += 1
    if c==100000:
        break