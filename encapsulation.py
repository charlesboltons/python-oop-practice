class Account:
    def __init__(self, balance=0):
        self.__balance = balance
    def deposit(self, amt):
        self.__balance += amt
    def get_balance(self):
        return self.__balance
