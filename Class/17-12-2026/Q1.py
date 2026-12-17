# find target number in a list with use of for and break.

nums = [11, 34, 24, 65, 30]
target = int(input())

# if target in nums:
#     print("Number Found")
# else:
#     print("Number Not Found")


for i in nums:
    if i == target:
        print("Number Found")
        break
else:
    print("Number Not Found")
    