product_name = input("Product name: ").strip().title()
revenue = float(input("Total revenue (£): "))
cost = float(input("Total cost (£): "))

profit = revenue - cost
margin_pct = profit / revenue * 100

print(f"{product_name}: profit £{profit:,.2f} ({margin_pct:.1f}% margin)")
