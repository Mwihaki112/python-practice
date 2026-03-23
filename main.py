# import random

# lower = "abcdefghijklmnopqrstuvwxyz"
# upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#numbers = "0123456789"
#symbols = "!@#$%^&*()_-+=?<>[]/"

#all_chars = lower + upper + numbers + symbols
#length = int(input("Enter a length: "))

#password = ''.join(random.sample(all_chars, length))
#print("Generated password:", password)

from converter import convert_currency

rates = {
    "USD": {"KES": 150, "EUR": 0.85},
    "KES": {"USD": 0.0067},
    "EUR": {"USD": 1.18}
}

amount = float(input("Enter an amount: "))
from_currency = input("From currency:").upper()
to_currency = input("To currency:").upper()


result = convert_currency(amount, from_currency, to_currency, rates)

print("Converted amount:", result)