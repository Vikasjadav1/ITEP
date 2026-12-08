# 15. Word Frequency Counter

# Count frequency of each word in a text file.

# Example:

# Python -> 5
# Java -> 2
result={}
with open("15.txt","r") as f:
    data=f.read()
    data=data.split()
    for word in data:
        if word in result:
            result[word]=result[word]+1
        else:
            result[word]=1
            

for key in result:
    print(f"{key} : {result[key]}")
        

