#Calculation of the bill, tip, and number of people to split it with.

def sum_bill():
    tot_bill = float(input("enter your total bill "))
    percentage_str = float(input ("Insert the percentage that would you like to give as a tip (es. 20 per 20%): "))
    bill_split = int(input("How many people need to split the bill? "))

    tip_amount = tot_bill * (percentage_str/100)
    total_with_tip = ( tot_bill + tip_amount) / bill_split

    return total_with_tip

#final result
result = sum_bill()

print(f"Each one of you must pay: {result: } $, tip included")
