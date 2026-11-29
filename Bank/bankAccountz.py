class BankAccount:
    def __init__(self,account_holder, balance):
        self.account_holder =account_holder
        self.__balance = balance

    def info (self):
        print(f"Name: {self. account_holder}")
        print(f"Balance: {self.__balance}")

account1 = BankAccount("Big wiz", 1000)
account1.info()
