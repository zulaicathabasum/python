a = int(input())
d = int(input())

p = (d / a) * 100

if p >= 95:
    print(f"Attendance Percentage: {p:.2f}%")
    print("Excellent Attendance")
elif p >= 85:
    print(f"Attendance Percentage: {p:.2f}%")
    print("Good Attendance")
elif p >= 75:
    print(f"Attendance Percentage: {p:.2f}%")
    print("Eligible for Examination")
else:
    print(f"Attendance Percentage: {p:.2f}%")
    print("Not Eligible")


