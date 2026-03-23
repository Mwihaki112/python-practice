def convert_currency(amount, from_currency, to_currency, rates):
    if from_currency == to_currency:
        return amount
    return amount * rates[from_currency] [to_currency]