from employee import Employee


def main():
    employees = [
        Employee(101, "Ayesha Khan", "HR"),
        Employee(102, "Bilal Ahmed", "Engineering"),
    ]

    print("=== Employee Management System ===")
    for employee in employees:
        print(employee)


if __name__ == "__main__":
    main()
