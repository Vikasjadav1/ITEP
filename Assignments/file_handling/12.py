# 12. File Merge Program

# Merge contents of 3 files into one file.
# 12. File Merge Program
# Merge contents of 3 files into one file.

file1_data = ""
file2_data = ""

try:
    with open("12.2.txt", "r") as f1:
        file1_data = f1.read()

    with open("12.3.txt", "r") as f2:
        file2_data = f2.read()

    with open("12.1.txt", "a") as f:
        f.write("\n"+file1_data)
        f.write("\n"+file2_data)

    print("All files merged successfully!")

except OSError as e:
    print("Something went wrong:", e)
