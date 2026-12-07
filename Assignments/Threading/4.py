# Q4. Identify the current thread

# Create five threads and print:
# - Thread name.
# - Thread ID.
# - Whether the thread is alive.
# - Main thread name.
# Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().
import threading
from threading import Thread,current_thread
class Example(Thread):
    def run(self):
        print(f"thread name : {current_thread().name} ")
        print(f"thread id : {threading.get_ident()}")
        

main = threading.main_thread()
print(f"main thread name : {main.name}")

t1=Example()
t2=Example()
t3=Example()
t4=Example()
t5=Example()

t1.name="t1 thread"

t2.name="t2 thread"

t3.name="t3 thread"

t4.name="t4 thread"

t5.name="t5 thread"

print(t1.is_alive())
t1.start()
print(t1.is_alive())

print(t2.is_alive())
t2.start()
print(t2.is_alive())

print(t3.is_alive())
t3.start()
print(t3.is_alive())

print(t4.is_alive())
t4.start()
print(t4.is_alive())

print(t5.is_alive())
t5.start()
print(t5.is_alive())
