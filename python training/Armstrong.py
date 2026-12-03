n=int(input())
temp=n
c=0
t=0
digit=0
while temp > 0:
  c+=1
  temp=temp//10
  
temp=n  
while temp > 0:
    digit = temp % 10
    t=t+digit**c
    temp=temp//10
    
if t==n:
  print("Armstrong Number")
else:
  print("Not Armstrong Number")
