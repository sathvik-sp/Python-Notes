class Bank:

    # Class Variable / Static Variable
    bankName = "HDFC"

    def __init__(self):
        # Instance Variable
        self.bankBalance = 0

    # Instance Method
    def depositMoney(self, amount):
        self.bankBalance += amount
        print(f"₹{amount} deposited.")

    # Instance Method
    def withdrawMoney(self, amount):
        self.bankBalance -= amount
        print(f"₹{amount} withdrawn.")

    # Instance Method
    def printBalance(self):
        print("Current Balance:", self.bankBalance)

    # Class Method
    @classmethod
    def displayBankName(cls):
        print("Bank Name:", cls.bankName)

    # Static Method
    @staticmethod
    def displayWelcomeMessage():
        print("Welcome to the Banking Application!")


# Object Creation
b1 = Bank()

# Calling Static Method
Bank.displayWelcomeMessage()

# Calling Class Method
Bank.displayBankName()

# Calling Instance Methods
b1.depositMoney(1000)
b1.withdrawMoney(100)
b1.printBalance()