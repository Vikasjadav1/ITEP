# Q5. Use join()

# Create two threads:
# - First thread prints numbers 1–10.
# - Second thread prints numbers 11–20.
# Ensure the main thread waits until both threads finish before printing Main thread completed.

from threading import Thread,current_thread
def first_thread():
    for i in range(1,11):
        print(f"{i} {current_thread().name}")

def second_thread():
    for i in range(11,21):
        print(f"{i} {current_thread().name}")

t1=Thread(target=first_thread)
t2=Thread(target=second_thread)

t1.name="first thread"
t2.name="second thread"

print("MAIN THREAD")

t1.start()
t1.join()
t2.start()
t2.join()

print("main thread ended....")