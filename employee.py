class Employee:
    def __init__(self, employee_id, name, department,salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary= salary

    def __str__(self):
        return f"{self.employee_id} | {self.name} | {self.department} | {self.salary}"
