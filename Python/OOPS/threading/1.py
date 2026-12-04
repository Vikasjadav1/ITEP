from threading import Thread

class First(Thread):
    def run(self):
        for _ in range(5):
            print("chekuu.......")

class Second(Thread):
    def run(self):
        for _ in range(5):
            print("pikku.......")


t1 = First()  
t2 = Second()

t1.start() 
t2.start()