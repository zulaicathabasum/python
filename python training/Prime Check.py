n=int(input())
c=0
if n<=1:
  print("Not Prime Number")
else:
  c=0
  for i in range(1,n+1):
    if n%i==0:
      c+=1
  print("Prime Number" if c==2 else "Not Prime Number")

"""for i in range(2,(n//2)+1):
    if n%i==0:
      print("not pn")
        break
  else:
    print("pn")"""
