n=abs(int(input()))
l=s=-1
while n>0:
  d=n%10
  if d>l:
    s=l
    l=d
  elif d>s and d!=l:
    s=d
  n=n//10  
  
print(s)  
