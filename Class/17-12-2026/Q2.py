# To print all characters in a string except vowels using continue.

string = input()

for i in string:
    if i in "aeiouAEIOU":
        continue
    else:
        print(i, end ="")

