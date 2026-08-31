# Create heading called financial calculators.
# Explain what the investment and bond calculators do.
# Request input from user , "Enter either 'investment' or 'bond' from the menu above to proceed."
# The way the user types in bond and investment should be valid. lower()
# Use if , elif and else statement so that the option the user chooses shows on the screen and if user enters the wrong statement.
# If the user inputs investment :
# Request input from user to enter : amount of money for investment, interest rate and number of years.
# Store input as variables called investment_money , investment_interest_rate and investment_years.
# Request input from user to select interest type : simple or compound.
# Use if , elif and else in a nested if format under the elif for innvestment
# If the user picked bond ask the following :
# "Present value of the house" , "Interest rate" and "Months planned to repay the bond"
# Split up bond formula and then calculate repayment.
# Print out variables.
# NB working with money therefore : use float() when doing calculations.

import math
# Introduction and initial input
print("Financial Calculators")

print("Investment - to calculate the amount of interest you'll earn on your investment.")

print("Bond - to calculate the amount you'll have to pay on a home loan.")

calculator_type = input("Enter either 'investment' or 'bond' from the menu above to proceed: ")

lower_calculator_type = calculator_type.lower()
# Bond initial input and calculations.
if lower_calculator_type == "bond": 
    monthly_interest = float(input("Enter interest: "))
    p_present_value = float(input("Enter present value: "))
    n_number_months = int(input("Enter months: "))
    i_monthly_interest = ( monthly_interest / 100 ) / 12

    repayment = (float(i_monthly_interest)*p_present_value)/(1-(1+float(i_monthly_interest))**(-n_number_months))
    print(round(repayment,2))
# Investment input.
elif lower_calculator_type == "investment": 
    investment_money = float(input("Deposit amount: R "))
    investment_interest_rate = float(input("Enter interest rate , (only the number): "))
    investment_years = float(input("Number of years on investment: "))
    interest = input("Enter either 'simple' or 'compound' for interest: ")
   
    lower_interest = interest.lower()
    # Investment simple interest calculations.
    if lower_interest == "simple":  
        amount = investment_money * (1 + (investment_interest_rate / 100) * investment_years)
    
        print("Simple interest: R", amount)
    # Investment compound interest calculations.
    elif lower_interest == "compound": 
        amount = investment_money * math.pow((1 + (investment_interest_rate / 100)), investment_years)
        
        print("Compound interest: R", round(amount, 2))
    # Error messages.
    else:
        print("Entered an invalid entry. Please either pick simple or compound.")

else:
     print("You have entered an invalid entry. Please enter either 'bond' or 'investment'.")
