
# Bài tập class tuần 7

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_info(self):
        print(f"{self.owner} - {self.balance}")

    def withraw(self, amount):
        if amount > self.balance:
            print('Không đủ số dư')
        else:
            self.balance -= amount

acc = Account("An", 100)
acc.deposit(50)
acc.deposit(30)
acc.withraw(50)
acc.withraw(1000)
acc.show_info()