s1=int(input())
s2=int(input())
s3=int(input())
s4=int(input())
s5=int(input())
tot=s1+s2+s3+s4+s5
a=tot/5
print(f"Total Marks: {tot}")
print(f"Average Marks: {a:.2f}")
if a >= 90:
    print("Grade: A")
elif (a >= 80 and a <= 89):
    print("Grade: B")
elif (a >= 70 and a <= 79):
    print("Grade: C")
elif (a >= 60 and a <= 69):
    print("Grade: D")
elif (a >= 50 and a <= 59):
    print("Grade: E")    
else:
    print("Grade: Fail")
