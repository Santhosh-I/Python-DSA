n = int(input())
total = 0
while n > 0:
    d = n % 10
    total = total * 10 + d
    n = n // 10

print(total)