# Q6. Thread with arguments

# Create a function that accepts:
# - Student name.
# - Roll number.
# - Marks.
# Execute the function using a thread and pass arguments using args.

from threading import Thread

def student(name,roll_num,marks):
    print(f"name : {name}")
    print(f"roll number : {roll_num}")
    print(f"marks : {marks}")

s=Thread(target=student,args=["vikas",101,50])
s.start()