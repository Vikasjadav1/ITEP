# 2. Count Characters

# Using r+ mode:

# Open a file
# Read all contents
# Print total number of characters
count = 0

try:
    with open("1.txt", "r+") as f:
        data = f.read()

        for char in data:
            count += 1

        print("Total characters:", count)

except OSError as e:
    print("Error:", e)