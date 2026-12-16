
#FUNCTION: bonus() with *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


#CUSTOM EXCEPTION

class InvalidSalaryError(Exception):
    pass


#EMPLOYEE CLASS

class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


#MANAGER CLASS - INHERITANCE

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


#Testing OOP

emp = Employee("Arun", 30000)

print("\nEmployee Details:")
print(emp.get_details())
print("Annual Salary:", emp.annual_salary())

manager = Manager("Priya", 60000, 5)

print("\nManager Details:")
print(manager.get_details())


#EXCEPTION HANDLING: try, except, finally

try:
    invalid_emp = Employee("Test", -500)

except InvalidSalaryError as e:
    print("\nError:", e)

finally:
    print("Transaction finished")


#EMPLOYEE DATA

employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"}
]

#LIST COMPREHENSION
#Get names with salary above 50000

above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", above_50000)


#MAP AND LAMBDA
# Add 10% salary raise

salaries = list(map(
    lambda emp: emp["salary"] * 1.10,
    employees
))

print("\nSalary after 10% raise:", salaries)

#FILTER AND LAMBDA
# Keep Chennai employees

chennai_employees = list(filter(
    lambda emp: emp["city"] == "Chennai",
    employees
))

chennai_names = [
    emp["name"] for emp in chennai_employees
]

print("\nChennai:", chennai_names)


#FOR LOOP WITH CONTINUE AND BREAK

salary_list = [30000, 0, 45000, 60000, 90000, 75000]

print("\nLoop demonstration:")

for salary in salary_list:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Salary:", salary)
