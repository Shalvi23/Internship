
def calculate_salary():
    basic = float(input("Enter the basic salary: "))
    hra = 0.2 * basic
    da = 0.1 * basic
    gross_salary = basic + hra + da

    if gross_salary > 50000:
        bonus = 0.05 * gross_salary
    else:
        bonus = 0.02 * gross_salary 

    final_salary = gross_salary + bonus

    print(f"Basic Salary: ₹{basic:.2f}")
    print(f"Gross Salary: ₹{gross_salary:.2f}")
    print(f"Bonus: ₹{bonus:.2f}")
    print(f"Final Salary: ₹{final_salary:.2f}")

calculate_salary()