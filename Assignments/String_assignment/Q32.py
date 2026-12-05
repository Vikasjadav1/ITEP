s = "babad"

length = 0
result = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):

        temp = s[i:j]

        if temp == temp[::-1] and length < len(temp):
            result = temp
            length = len(temp)

print(result)
print(length)