def pay_roll():
    staff = [
        {"name": "Ada", "hours": 45},
        {"name": "Tunde", "hours": 30}
    ]
 
    for person in staff:
        name = person["name"]
        hours = person["hours"]

        normal_pay = hours * 1000
        overtime_bonus = 0

        if hours > 40:
            overtime_bonus = (hours - 40) * 500

        total_pay = normal_pay + overtime_bonus

        print("--- PAYSLIP ---")
        print("Name:", name)
        print("Hours worked:", hours)
        print("Normal pay:", normal_pay)
        print("Overtime bonus:", overtime_bonus)
        print("Total pay:", total_pay)

pay_roll()