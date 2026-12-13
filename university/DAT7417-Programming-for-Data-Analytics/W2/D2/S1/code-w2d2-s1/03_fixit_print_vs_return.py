# Fix-it 1: this file has 1 problem. Run it and read the last line of the red text.
# After the fix, the output is: Total with VAT: 70.0
def total_with_vat(price):
    vat = price * 0.20
    print(price + vat)


total = total_with_vat(50)
print("Total with VAT:", total + 10)
