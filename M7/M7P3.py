count = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter your last name: ")
    exam1 = float(input("Enter the first exam score: "))
    exam2 = float(input("Enter the second exam score: "))

    average = (exam1 + exam2) / 2
    count = count + 1

    print(f"Last name: {last_name}")
    print(f"Average: {average:.2f}")

    response = input("Do you want to enter another student? (Yes/No): ")

print(f"Number of students: {count}")
