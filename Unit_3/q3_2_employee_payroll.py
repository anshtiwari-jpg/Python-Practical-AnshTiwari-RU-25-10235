# Name: Ansh Tiwari
# ERP ID: RU-25-10235
# Unit: 3
# Question Number: 3.2


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"{self.emp_id:<7}{self.name:<16}{self.department:<14}{self.role():<10}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def role(self):
        return "Intern"


def payroll_report(staff):
    print("=" * 62)
    print(f"{'MONTHLY PAYROLL REPORT':^62}")
    print("=" * 62)
    print(f"{'ID':<7}{'Name':<16}{'Dept':<14}{'Type':<10}{'Salary':>12}")
    print("-" * 62)
    total = 0
    for emp in staff:
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 62)
    print(f"{'TOTAL EXPENDITURE':<47}{total:>15,.2f}")
    print("=" * 62)


def main():
    staff = [
        FullTimeEmployee("E001", "Dr. Anita Rao", "Physics", 80000, 20, 10, 5000),
        FullTimeEmployee("E002", "Prof. Sunil Rai", "Maths", 95000, 25, 12, 8000),
        PartTimeEmployee("E003", "Meena Shah", "English", 800, 60),
        PartTimeEmployee("E004", "Karan Verma", "CS", 1000, 45),
        Intern("E005", "Riya Das", "CS", 15000, 92),
        Intern("E006", "Aman Gupta", "Library", 12000, 80),
    ]
    payroll_report(staff)

    print("\nSalary by employee type:")
    summary = {}
    for emp in staff:
        summary[emp.role()] = summary.get(emp.role(), 0) + emp.calculate_salary()
    for role, amt in summary.items():
        print(f"  {role:<10}{amt:>12,.2f}")


if __name__ == "__main__":
    main()
