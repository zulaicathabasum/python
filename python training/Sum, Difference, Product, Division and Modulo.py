A,B = map(int,input().split())
print(A+B)
print(A-B)
print(A*B)
if A<0 or B<0 :
  x=abs(A)//abs(B)
  y=abs(A)%abs(B)
  print(x*-1)
  print(y*-1)  
else :  
  print(A//B)  
  print(A%B)
