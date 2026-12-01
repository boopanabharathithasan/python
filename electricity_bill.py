
def calculate_late_fee(days):
    if days < 0:
        return -1
    elif days == 0:
        return 0
    elif days <= 5:
        return days * 5
    else:
        return days * 10


days = int(input("Enter delayed days: "))

fine = calculate_late_fee(days)

if fine == -1:
    print("Invalid input! Days cannot be negative.")
else:
    print(f"Delayed Days: {days}")
    print(f"Total Late Fee: Rs.{fine}")
