# 1. Read and Modify First Word

# Using r+ mode:

# Create a file containing:

# Hello World
# Replace Hello with Hi

try:
    with open("1.txt","r+") as f:
        data=f.read()
        print(f"original data : {data}")
        new_data=data.replace("Hello","Hi")
        print(f"after replace hello with hi : {new_data}")
        f.seek(0)
        f.write(new_data)
        f.truncate()
 
except OSError as e:
    print("error")
