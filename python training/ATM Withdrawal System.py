tot = int(input())
withdraw  = int(input())
balance = tot - withdraw
if balance > 0:
    if withdraw > 0:
        if withdraw % 100 == 0:
            if balance >= 1000:
                print(f"Remaining Balance: {balance}") 
            else:
                print("Minimum balance of Rs. 1000 must be maintained")
        else:
            print("Withdrawal amount must be a multiple of 100")
    else:
        print("Invalid withdrawal amount")
else:
    print("Insufficient balance")
  
  
