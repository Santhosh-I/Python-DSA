# Find elements that appear exactly once:

t = (10, 20, 30, 20, 40, 10, 50)
res = ()
freq = {}
for i in t:
    freq[i] = freq.get(i,0) + 1

for i in t:
    if freq[i] == 1:
        res = res + (i,)

print(res)
