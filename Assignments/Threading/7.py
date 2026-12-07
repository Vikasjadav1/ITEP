# Q7. Thread using target and class

# Implement the same task using two approaches:
# 1. Thread(target=function)
# 2. Inheriting from Thread class.

from threading import Thread

class Task(Thread):
    def run(self):
        print("class based thread")

def task():
    print("func based thread")

t1=Task()
t1.start()

t2=Thread(target=task)
t2.start()

