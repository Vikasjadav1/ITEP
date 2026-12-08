# 3. Create and Write

# Using w+ mode:

# Create a file named notes.txt
# Write 5 lines into it
# Read and display all lines

try:
    with open("notes.txt","w+")as f:
        data=["infobeans\n","infobeans foundation\n","indore\n","infobeans foundation\n","infobeans foundation indore\n"]
        f.writelines(data)
        print("write operation successfull")
        f.seek(0)
        data=f.readlines()
        print("".join(data))
except OSError as e:
    print("error")