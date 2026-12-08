# 5. Cursor Position Practice

# Using tell() and seek():

# Write data to a file
# Print cursor position after each operation
# Move cursor to different locations

try:
    with open("5.txt","w") as f:
        print(f"cursor position before adding data : {f.tell()}")
        data=input("enter data : ")
        f.write(data)
        print(f"cursor position after adding data : {f.tell()}")
        print(f"changing cursor : {f.seek(5)}")
except OSError:
    print("error")