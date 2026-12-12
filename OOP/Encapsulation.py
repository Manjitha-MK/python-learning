class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative.")

    def display_balance(self):
        print("Owner:", self.owner)
        print("Balance:", self.__balance)

owner1 = BankAccount("Kmal", 10000)
print(owner1.get_balance())
owner1.set_balance(15000)
print("Update balance:", owner1.get_balance())
owner1.set_balance(-5000)  # Attempt to set a negative balance
print("Final balance:", owner1.get_balance())