actual_cost = float(input("Please enter product price!"))
sell_amount = float(input("Please enter sell amount!"))

if(sell_amount > actual_cost):
    amount = sell_amount - actual_cost
    print("Total Profit = {0}" .format(amount))
elif (sell_amount < actual_cost):
    print("You scammed your self.")
else:
    print("You lost nothing and gained nothing")