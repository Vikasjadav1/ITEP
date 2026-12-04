# from threading import Thread,Lock,current_thread
# import time

# class Task1:
#     def __init__(self):
#         self.lock=Lock()

#     def m1(self,obj_b):
#         self.lock.acquire()
#         for _ in range(5):
#             print(f"{current_thread().name} executing m1...")
#             time.sleep(1)
#             obj_b.m2(self)
#         self.lock.release()

# class Task2:
#     def __init__(self):
#         self.lock=Lock()

#     def m2(self,obj_a):
#         self.lock.acquire()
#         for _ in range(5):
#             print(f"{current_thread().name} executing m1...")
#             time.sleep(1)
#             obj_a.m1(self)
#         self.lock.release()

# task1=Task1()
# task2=Task2()

# t1 = Thread(target=task1.m1, args=(task2,))
# t2 = Thread(target=task2.m2, args=(task1,))

# t1.name="Thread 1"
# t2.name="Thread 2"

# t1.start()
# t2.start()


from threading import Thread,Lock,current_thread
import time

class Task1:
    def __init__(self):
        self.lock=Lock()

    def m1(self,obj_b):
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m1...")
            time.sleep(1)
            obj_b.m2(self)
        self.lock.release()

    def m2(self):
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m2...")
            time.sleep(1)
        self.lock.release()

class Task2:
    def __init__(self):
        self.lock=Lock()

    def p1(self,obj_a):
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m1...")
            time.sleep(1)
            obj_a.m1(self)
        self.lock.release()

    def p2(self,obj_a):
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m1...")
            time.sleep(1)
        self.lock.release()

task1=Task1()
task2=Task2()

t1 = Thread(target=task1.m1, args=(task2,))
t2 = Thread(target=task1.m2, args=(task1,))

t1.name="Thread 1"
t2.name="Thread 2"

t1.start()
t2.start()