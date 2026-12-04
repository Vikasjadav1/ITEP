from threading import Thread,current_thread

class Test(Thread):
    def run(self):
        for _ in range(5):
            print(f"hello......{current_thread().name}")

t1=Test()
t2=Test()

t1.name="first thread"
t2.name="second thread"

t1.start()
t2.start()
            
for _ in range(5):
    print(f"{current_thread().name}")