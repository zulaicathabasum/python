n=int(input())
if n==0:
  print(1)
else:  
  s=0
  while n>0:
    d=n%10
    f=1
    if d!=0:
      for i in range(1,d+1):
        f=f*i
    s=s+f
    n=n//10
  print(s)  
