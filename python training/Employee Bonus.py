salary = float(input())
exp = int(input())

if exp > 10:
    bonus = salary * 0.2
elif exp >= 6:
    bonus = salary * 0.15
elif exp >= 3:
    bonus = salary * 0.1
else:
    bonus = salary * 0.05

final = salary + bonus

print("Bonus: Rs.", bonus)
print("Final Salary: Rs.", final)
