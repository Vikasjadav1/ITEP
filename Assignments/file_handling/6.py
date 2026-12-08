try:
    with open("6.txt", "r+") as f:

        data = f.read()

        newdata = data.replace("Python", "Java")

        f.seek(0)

        f.write(newdata)

        f.truncate()

        print("Replacement successful")

except OSError:
    print("Error")