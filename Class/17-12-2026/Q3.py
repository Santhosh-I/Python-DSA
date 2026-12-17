# Valid Anagram

s = "anagram"
t = "nagaram"

s = list(s)
if len(s) == len(t):
    for i in s:
        if i in t:
            t = t.replace(i,"",1)

    print(t == "")

else:
    print(False)