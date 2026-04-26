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

print(&quot;PIN Verified Successfully&quot;)
self.attempts = 0
return True

except InvalidPINError:

print(&quot;Incorrect PIN&quot;)
return False

except AccountBlockedError:
print(&quot;Account Blocked&quot;)
return False

def withdraw(self, amount):
try:
if self.attempts == 3:
raise AccountBlockedError

if amount &gt; self.balance:
print(&quot;Insufficient Balance&quot;)
else:
self.balance -= amount
print(&quot;Amount Withdrawn:&quot;, amount)
print(&quot;Remaining Balance:&quot;, self.balance)

except AccountBlockedError:
print(&quot;Account Blocked&quot;)

name = input(&quot;Enter Name: &quot;)
pin = int(input(&quot;Set PIN: &quot;))
balance = float(input(&quot;Enter Balance: &quot;))

user = ATM(name, pin, balance)

count = 0
while count &lt; 3:

entered_pin = int(input(&quot;Enter PIN: &quot;))

if user.verify_pin(entered_pin):
choice = input(&quot;Do you want to withdraw? (yes/no): &quot;)
if choice.lower() == &quot;yes&quot;:
amount = float(input(&quot;Enter amount: &quot;))
user.withdraw(amount)
break

count += 1

if user.attempts == 3:
print(&quot;Account Blocked&quot;)
