from employee import Employee


def main():
    employees = [
        Employee(101, "Ayesha Khan", "HR", 55000),
        Employee(102, "Bilal Ahmed", "Engineering", 85000),
        Employee(103, "Ali", "IT", 60000),
        Employee(104, "Ahmed", "HR",50000),
        Employee(105, "Usman", "Finance",70000),

    ]

    print("=== Employee Management System ===")
    for employee in employees:
        print(employee)


if __name__ == "__main__":
    main()
