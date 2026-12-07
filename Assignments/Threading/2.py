# Q2. Thread using Thread class

# Create a class NumberThread by inheriting from Thread.
# - Override the run() method.
# - Print numbers from 1 to 20.
# - Create and start three objects of this class.

from threading import Thread,current_thread

class NumberThread(Thread):
    def run(self):
        for i in range(1,21):
            print(i,current_thread().name)

t1=NumberThread()
t2=NumberThread()
t3=NumberThread()

t1.name="t1 thread"

t2.name="t2 thread"

t3.name="t3 thread"

t1.start()
t2.start()
t3.start()