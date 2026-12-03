age = int(input())
tic = int(input())
if age < 12:
    dis = tic * 0.5
    final = tic - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")

elif age <= 25:
    dis = tic * 0.2
    final = tic - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")

elif age <= 59:
    dis = 0
    final = tic - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")

else:
    dis = tic * 0.3
    final = tic - dis
    print(f"Discount: Rs. {dis:.1f}")
    print(f"Final Ticket Price: Rs. {final:.1f}")
