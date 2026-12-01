s=input("enter a string")
vow=con=up=low=0
for ch in s:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vow+=1
        else:
            con+=1
    if ch.isupper():
        up+=1
    elif ch.islower():
        low+=1

print("vowel",vow)
print("consonant",con)
print("upper",up)
print("lower",low)

