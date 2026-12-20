# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        return self.base_salary * self.attendance_percent / 100


def generate_payroll(employees):
    print("\n" + "=" * 70)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary':>12}")
    print("=" * 70)
    total = 0
    for emp in employees:                       # polymorphism
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info()}{salary:>12,.2f}")
    print("-" * 70)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<50}{total:>12,.2f}")
    print("=" * 70)


def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Value cannot be negative.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")


def add_employee(employees):
    print("\nType: 1) Full-time  2) Part-time  3) Intern")
    kind = input("Choose type: ").strip()
    emp_id = input("Employee ID: ").strip()
    name = input("Name: ").strip()
    dept = input("Department: ").strip()
    if kind == "1":
        base = read_float("Base salary: ")
        hra = read_float("HRA %: ")
        da = read_float("DA %: ")
        bonus = read_float("Bonus: ")
        employees.append(FullTimeEmployee(emp_id, name, dept, base, hra, da, bonus))
    elif kind == "2":
        rate = read_float("Hourly rate: ")
        hours = read_float("Hours worked: ")
        employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))
    elif kind == "3":
        stipend = read_float("Fixed stipend: ")
        att = read_float("Attendance %: ")
        employees.append(Intern(emp_id, name, dept, stipend, att))
    else:
        print("Invalid type.")
        return
    print("Employee added.")


def main():
    employees = [
        FullTimeEmployee("F101", "Anil Rao", "IT", 50000, 20, 10, 5000),
        FullTimeEmployee("F102", "Sara Khan", "HR", 60000, 20, 10, 7000),
        PartTimeEmployee("P201", "Ravi Patel", "Maths", 500, 80),
        PartTimeEmployee("P202", "Neha Joshi", "Physics", 600, 60),
        Intern("I301", "Karan Mehta", "IT", 10000, 90),
        Intern("I302", "Divya Nair", "HR", 12000, 75),
    ]
    while True:
        print("\n===== PAYROLL SYSTEM =====")
        print("1. Show payroll report")
        print("2. Add employee")
        print("3. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            generate_payroll(employees)
        elif choice == "2":
            add_employee(employees)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()