# 8. Line Number Writer

# Using a+ mode:

# Append lines like:

# 1. Apple
# 2. Mango
# 3. Banana

# Automatically maintain numbering.


try:
    with open("fruit.txt","a+") as f:
        f.seek(0)
        lines=f.readlines()

        count=len(lines)

        fruits = ["Apple", "Mango", "Banana"]

        for fruit in fruits:
            count+=1
            f.write(f"{count}. {fruit}\n")


        print("Data added successfully")

except OSError as e:
    print("Error:", e)