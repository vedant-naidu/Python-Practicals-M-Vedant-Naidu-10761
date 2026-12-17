# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 3
# Question    : 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Department: {self.department}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        super().display_info()
        print(f"Type: Full Time | Basic: {self.base_salary} | HRA: 20% | "
              f"DA: 10% | Bonus: {self.bonus}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"Type: Part Time | Rate: {self.hourly_rate}/hr | "
              f"Hours: {self.hours_worked}")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance   # percentage

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100

    def display_info(self):
        super().display_info()
        print(f"Type: Intern | Stipend: {self.base_salary} | "
              f"Attendance: {self.attendance}%")


employees = [
    FullTimeEmployee("E101", "Anita Sharma", "Computer Science", 60000, 5000),
    FullTimeEmployee("E102", "Rahul Verma", "Mathematics", 55000, 4000),
    PartTimeEmployee("E201", "Priya Singh", "Physics", 500, 60),
    PartTimeEmployee("E202", "Amit Das", "English", 450, 40),
    Intern("E301", "Neha Gupta", "Computer Science", 12000, 90),
]

print("=============== MONTHLY PAYROLL REPORT ===============")
total = 0
for employee in employees:      # polymorphism
    employee.display_info()
    salary = employee.calculate_salary()
    total += salary
    print(f"Monthly Salary: Rs. {salary:,.2f}")
    print("-" * 54)

print(f"Total Employees  : {len(employees)}")
print(f"Total Expenditure: Rs. {total:,.2f}")