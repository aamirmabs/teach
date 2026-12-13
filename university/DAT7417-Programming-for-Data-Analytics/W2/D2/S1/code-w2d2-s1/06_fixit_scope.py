# Fix-it 3: this file has 1 problem. Run it and read the last line of the red text.
# After the fix, the output is: Price with VAT: 60.0
def add_vat(price):
    total = price * 1.2
    return total


add_vat(50)
print("Price with VAT:", total)
