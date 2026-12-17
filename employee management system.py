def get_employee_details():
    employee_names = []
    name1, name2, name3, name4 = input("Enter four employee names separated by commas: ").split(",")
    employee_names.extend([name1.strip(), name2.strip(), name3.strip(), name4.strip()])

    salary1, salary2, salary3, salary4 = input("Enter four employee salaries separated by commas: ").split(",")
    salary_list = [int(salary1), int(salary2), int(salary3), int(salary4)]
    return employee_names, salary_list


def display_employees(employee_names, salary_list):
    print("\n--- Employee Details ---")
    for i, (name, salary) in enumerate(zip(employee_names, salary_list), start=1):
        print(i, name, salary)

def search_employee(employee_names):
    search_name = input("Enter the search name: ").strip()
    if search_name in employee_names:
        print("employee name found")
    else:
        print("employee name not found")
def salary_summary(salary_list):
    print("\n--- Salary Summary ---")
    avgr = sum(salary_list) / len(salary_list)
    total_salary = sum(salary_list)
    print("total salary:", total_salary)
    print("average salary:", avgr)
    print("highest salary:", max(salary_list))
    print("lowest salary:", min(salary_list))
def assign_grades(employee_names, salary_list):
    print("\n--- Employee Grades ---")
    for name, salary in zip(employee_names, salary_list):
        if salary > 40000:
            print(f"{name}: EMPLOYEE GRADE:A")
        elif salary > 30000:
            print(f"{name}: EMPLOYEE GRADE:B")
        elif salary > 20000:
            print(f"{name}: EMPLOYEE GRADE:C")
    else:
        print("EMPLOYEE GRADE:D")


if __name__ == "__main__":
    names, salaries = get_employee_details()
    display_employees(names, salaries)


    salary_summary(salaries)
    assign_grades(names, salaries)

    