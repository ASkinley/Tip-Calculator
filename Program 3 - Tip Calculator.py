print("Welcome To The Tip Calculator")

Bill = float(input("What Was Your Total Bill? "))

Tip = int(input ("What Percentage Tip Would You Like To Give? 10%, 12%, 15%"))

People = int(input("how many people to split the bill? "))

Tip_As_Percent = Tip / 100

Total_Tip_Amount = Bill * Tip_As_Percent

Total_Bill = Bill + Total_Tip_Amount

Bill_Per_Person = Total_Bill / People

Final_Amount = round(Bill_Per_Person, 2)

print(f"Each Person Should Pay: £{Final_Amount}")