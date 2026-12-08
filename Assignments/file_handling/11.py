# 11. In-place Text Editor

# Using r+:

# Modify only specific positions in file
# Example:
# Replace character at position 10

try:
    with open("11.txt","r+") as f:
        data=f.read()
        f.seek(9)
        f.write("f")
        print("Replace character at position 10 success.....")
except OSError:
    print("error")