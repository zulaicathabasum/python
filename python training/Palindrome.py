num=int(input())
rev=0
temp = num
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("YES" if temp==rev else "NO")
