# M3: Water Bottle Packer. This file has 2 bugs. Fix them.
# Check: 3200 should give: 6 full bottles, 200 ml left over
total_ml = int(input("Total water (ml): "))
full_bottles = total_ml / 500
remainder_ml = total_ml // 500
print(f"{full_bottles} full bottles, {remainder_ml} ml left over")
