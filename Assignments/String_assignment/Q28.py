# 28. Check whether one string is a rotation of another.
# Example: "abcd" and "cdab" → True

s1="abcd"
s2="cbab"


for i in range(len(s1)):
    char=s2[0]
    if char==s1[i]:
        s1=s1[i:]+s1[:i]
        
if s1==s2:
    print("Same")
else:
    print("not")