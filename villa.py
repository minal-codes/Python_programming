villa_cost = float(input("Enter the total cost of the villa: "))
saving_rate = float(input("Enter the saving rate : "))

if saving_rate <= 0:
    print("ERROR")
else:
    portion_down_payment = 0.25
    annual_salary = 1200000
    annual_return_rate = 0.04
    current_savings = 0.0
    months = 0

    down_payment = villa_cost*portion_down_payment

    while current_savings< down_payment:
        monthly_return = current_savings * annual_return_rate / 12
        monthly_saving = (annual_salary/12)* saving_rate
        current_savings +=monthly_return + monthly_saving
        months += 1

    print("Months required: ", months)
    print("down payment amount:", down_payment)
    print("final savings amount:", round(current_savings , 2))
   