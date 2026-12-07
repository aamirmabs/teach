"""Walkthrough 2B: Interactive product profit and margin calculator."""

product_name = input("Enter product name: ").strip().title()
revenue = float(input("Enter total revenue (£): "))
cost = float(input("Enter total cost (£): "))

profit = revenue - cost
margin_pct = (profit / revenue) * 100

print(f"\n{product_name}: Profit = £{profit:,.2f} ({margin_pct:.1f}% margin)")
