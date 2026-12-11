class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   #private attribute

    def deposite(self, amount):
        if amount > 0:
            self.__balance += amount
            return "Amount deposite successfully!"

        return "Invalid amount"

    def getBalance(self):
        return self.__balance

account = BankAccount(5000)
account.deposite(3000)
print(account.getBalance())