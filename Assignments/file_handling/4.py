# 4. Append User Input

# Using a+ mode:

# Ask user for a sentence
# Append it to a file
# Display complete file content

try:
    with open("4.txt","a+")as f:
        data=input("enter a sentence : ")
        f.write(data)
        f.seek(0)
        data=f.read()
        print(f"data inside the file : {data}")
except OSError as e:
    print(error)

