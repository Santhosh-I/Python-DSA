# Tuple append

s = (10,20,30,40,50)
t = ()

for i in range(len(s)):
    t = t + (s[-i - 1],)

print(tuple(t))