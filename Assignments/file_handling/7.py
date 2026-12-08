# 7. Copy File Content

# Using file modes:

# Read one file
# Write contents into another file
try:
    with open("7.1.txt", "r") as f1:
        data = f1.read()

    with open("7.2.txt", "w") as f2:
        f2.write(data)

    print("File copied successfully!")

except OSError:
    print("Error occurred while copying file")


    