from employee import Employee


def main():
    employees = [
        Employee(101, "Ayesha Khan", "HR"),
        Employee(102, "Bilal Ahmed", "Engineering"),
        Employee(103, "Ali", "IT"),
        Employee(104, "Ahmed", "HR"),
        Employee(105, "Usman", "Finance"),

    ]

    print("=== Employee Management System ===")
    for employee in employees:
        print(employee)


if __name__ == "__main__":
    main()
