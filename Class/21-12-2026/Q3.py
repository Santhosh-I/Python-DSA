# Find all unique pairs whose sum equals the target:

t = (2, 4, 3, 5, 7, 8, 1, 6)
target = 9
# res = ()

# for i in range(len(t)):
#     for j in range(i+1,len(t) - 1):
#         if t[i] + t[j] == target:
#             res = res + ([t[i],t[j]],)

# print(res)

for i in t:
    if target - i in t:
        print(i,target - i)