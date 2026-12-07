# Q10. Implement Lock

# Create a bank account class with:
# balance = 10000



# Create two threads:
# - Thread 1 withdraws ₹7000.
# - Thread 2 withdraws ₹5000.
# Use Lock to prevent inconsistent balance updates.

from threading import Thread,Lock

class Account:
    def __init__(self):
        self.balance=100000
        self.lock=Lock()

    def withdraw(self,amount):
        self.lock.acquire()
        if amount>self.balance:
            print("insufficient balance.......")
        else:
            self.balance-=amount
            print(f"{amount} withdraw successfull")
        self.lock.release()

obj=Account()
t1=Thread(target=obj.withdraw,args=[7000])
t2=Thread(target=obj.withdraw,args=[5000])
t2.start()
t1.start()
