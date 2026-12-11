total_pay = 0
count = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter the employee last name: ")
    hours = float(input("Enter the hours worked: "))
    rate = float(input("Enter the rate of pay: "))

    if hours > 40:
        gross_pay = 40 * rate + (hours - 40) * rate * 1.5
    else:
        gross_pay = hours * rate

    total_pay = total_pay + gross_pay
    count = count + 1

    print(f"Last name: {last_name}")
    print(f"Gross pay: ${gross_pay:.2f}")

    response = input("Do you want to enter another employee? (Yes/No): ")

if count > 0:
    average_pay = total_pay / count
else:
    average_pay = 0

print(f"Total gross pay: ${total_pay:.2f}")
print(f"Number of employees: {count}")
print(f"Average pay: ${average_pay:.2f}")
