# A tiny program for a small clinic
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50

total_revenue = patients_seen * fee_per_patient

print("Welcome to", clinic_name)
if total_revenue > 500:
    print("Great day! Revenue was", total_revenue)
else:
    print("Quiet day. Revenue was", total_revenue)
