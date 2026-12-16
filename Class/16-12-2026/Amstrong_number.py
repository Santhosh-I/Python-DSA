n = int(input())
real = n
result = 0

while n > 0:

    d = n % 10
    result = result + (d ** len(str(real)))
    n = n // 10

print(real == result)