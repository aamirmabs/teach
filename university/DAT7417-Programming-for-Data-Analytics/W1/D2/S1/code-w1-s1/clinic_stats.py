"""Walkthrough 2A: Basic clinic revenue calculation."""

clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
hours_open = 8

total_revenue = patients_seen * fee_per_patient
avg_per_hour = total_revenue / hours_open

print("Clinic:", clinic_name, "| Revenue:", total_revenue, "| Avg/hr:", avg_per_hour)
