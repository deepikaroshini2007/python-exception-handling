class InvalidPINError(Exception):
    pass

class AccountBlockedError(Exception):
    pass


class ATM:
    def __init__(self, name, pin, balance):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.attempts = 0

    def verify_pin(self, entered_pin):
        try:
            if self.attempts == 3:
                raise AccountBlockedError

            if entered_pin != self.pin:
                self.attempts += 1
                raise InvalidPINError

            print("PIN Verified Successfully")
            self.attempts = 0
            return True

        except InvalidPINError:
            print("Incorrect PIN")
            return False

        except AccountBlockedError:
            print("Account Blocked")
            return False

    def withdraw(self, amount):
        try:
            if self.attempts == 3:
                raise AccountBlockedError

            if amount > self.balance:
                print("Insufficient Balance")
            else:
                self.balance -= amount
                print("Amount Withdrawn:", amount)
                print("Remaining Balance:", self.balance)

        except AccountBlockedError:
            print("Account Blocked")


name = input("Enter Name: ")
pin = int(input("Set PIN: "))
balance = float(input("Enter Balance: "))

user = ATM(name, pin, balance)

count = 0
while count < 3:
    entered_pin = int(input("Enter PIN: "))

    if user.verify_pin(entered_pin):
        choice = input("Do you want to withdraw? (yes/no): ")
        if choice.lower() == "yes":
            amount = float(input("Enter amount: "))
            user.withdraw(amount)
        break

    count += 1


if user.attempts == 3:
    print("Account Blocked")
