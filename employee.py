class Employee:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department

    def __str__(self):
        return f"{self.employee_id} | {self.name} | {self.department}"
