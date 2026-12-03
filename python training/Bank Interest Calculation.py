da = int(input())

if da > 500000:
  ai = (da * 8) / 100
  ma = da + ai
  
elif da >= 200000:
  ai = (da * 6) / 100
  ma = da + ai
  
elif da >= 50000:
  ai = (da * 4) / 100
  ma = da + ai
  
else:
  ai = (da * 2) / 100
  ma = da + ai
  
print(f"Annual Interest: Rs. {ai:.2f}")
print(f"Maturity Amount: Rs. {ma:.2f}")
  
  
 
