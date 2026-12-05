# 31. Find the longest substring without repeating characters.
# Example: "abcabcbb" → 3 ("abc")

s="abcabcbbabdf"
length=0
s=list(s)
ans=[]

for i in range(len(s)):
    if s[i] not in ans:
        ans.append(s[i])
    else:
        while s[i] in ans:
            ans.pop(0)

        ans.append(s[i])

    length=max(length,len(ans))


print(length)