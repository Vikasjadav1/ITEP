# 34. Compress a string by counting consecutive repeated characters.
# Example: "aaabbccccd" → "a3b2c4d1"

s="aaabbccccfgfg"
count=1
result=""
for i in range(len(s)-1):
    if s[i]==s[i+1]:
        count+=1
    else:
        result+=s[i]*count
        count=1

result+=s[-1]*count
print(result)
