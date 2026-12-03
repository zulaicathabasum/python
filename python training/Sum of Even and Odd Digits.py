n=abs(int(input()))
e=0
o=0

while n>0:
  d = n%10
  if d%2==0:
    e=e+d
  else:
    o+=d
  n=n//10  
print(f"Sum of even digits={e}")
print(f"Sum of odd digits={o}")
