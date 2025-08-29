import math
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
c = 1
while True:
    if is_prime(c):
        print(c)
    c += 1
    if c==1000:
        break
