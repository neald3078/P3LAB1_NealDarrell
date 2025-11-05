# Darrell Neal II
# 11/05/2025
# P3LAB 
# Branching and Money Conversion


# Pseudocode / Logic:
# 1. Prompt the user to enter a money amount (float) up to two decimal places.
# 2. Convert the money amount to cents by multiplying by 100 and rounding.
# 3. Use floor division (//) to calculate the number of each coin:
#       - dollars = cents // 100
#       - quarters = remaining cents // 25
#       - dimes = remaining cents // 10
#       - nickels = remaining cents // 5
#       - pennies = remaining cents
# 4. Subtract the value of each coin from the total as you go.
# 5. For each denomination, only print if the count > 0.
# 6. Use singular/plural form properly (e.g., “1 Penny” vs. “2 Pennies”).
# 7. Display the final output neatly to the user. 


amount = float(input())
cents = round(amount * 100)
dollars = cents // 100
cents = cents % 100
quarters = cents // 25
cents = cents % 25
dimes = cents // 10
cents = cents % 10
nickels = cents // 5
cents = cents % 5
pennies = cents

def print_coin(value, singular, plural):
    if value > 0:
        if value == 1:
            print(f"{value} {singular}")
        else:
            print(f"{value} {plural}")

print_coin(dollars, "Dollar", "Dollars")
print_coin(quarters, "Quarter", "Quarters")
print_coin(dimes, "Dime", "Dimes")
print_coin(nickels, "Nickel", "Nickels")
print_coin(pennies, "Penny", "Pennies")
