# Q8. Sleep and execution

# Create three threads that print their names five times.

# Use time.sleep() with different delays and observe the execution order.

from threading import Thread,current_thread
import time

def task1():
    for i in range(5):
        time.sleep(3)
        print(f"{current_thread().name}")
        

def task2():
    for i in range(5):
        time.sleep(5)
        print(f"{current_thread().name}")
        

def task3():
    for i in range(5):
        time.sleep(1)
        print(f"{current_thread().name}")
       
t1=Thread(target=task1)
t2=Thread(target=task2)
t3=Thread(target=task3)

t1.name="t1 thread"
t2.name="t2 thread"
t3.name="t3 thread"

t1.start()
t2.start()
t3.start()