def calculate_simple_interest(principal, rate, time):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError('Values ​​cannot be negative')
    return principal * rate * time / 100

def calculate_compound_interest(principal, rate, time, n=1):
    if n <= 0 or not isinstance(n, int):
        raise ValueError('"n" must be a positive integer')
    return principal * (1 + rate/(100*n))**(n*time)

def calculate_tax(amount, tax_rate):
    if tax_rate < 0 or tax_rate > 100:
        raise ValueError('"tax_rate" cannot be less than zero or greater than one hundred')
    return amount * tax_rate / 100
