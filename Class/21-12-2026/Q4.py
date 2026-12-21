# Find the most frequently occuring element:

t = (10, 20, 30, 20, 40, 20, 10, 30)

freq = {}

# for i in t:
#     freq[i] = freq.get(i,0) + 1
# res = []
# for i in t:
#     res.append(freq[i])

# for i in set(t):
#     if freq[i] == max(res):
#         print(i)
max = 0
for i in t:
    freq[i] = freq.get(i,0) + 1

    if freq[i] > max:
        max = freq[i]

for i in set(t):
    if freq[i] == max:
        print(i)

# Simpler step

res = 0
max = 0

for i in t:
    c = 0
    for j in t:
        if i == j:
            c += 1

    if c > max:
        max = c
        res = i

print(res)