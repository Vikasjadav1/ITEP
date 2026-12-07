# Q9. Demonstrate race condition

# Create a global variable:
# counter = 0



# Create two threads that increment the counter 1,000,000 times each.
# - Execute without a lock.
# - Execute with a lock.
# - Compare the results.

from threading import Thread,Lock
lock = Lock()
counter=0

class Increment(Thread):
  
    def m1(self):
        lock.acquire()
        for i in range(1,101):
            global counter
            counter+=1
        print(f"counter inside lock : {counter}")
        lock.release()

    
    def m2(self):
        for i in range(1,101):
            global counter
            counter+=1
        print(f"counter without lock : {counter}")

task=Increment()
t1=Thread(target=task.m1)
t2=Thread(target=task.m2)
t1.start()
t2.start()
