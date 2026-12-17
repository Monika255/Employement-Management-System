
employee_names=[]
name1,name2,name3,name4=input("enter the three employee names:").split(",")
employee_names.extend([name1,name2,name3,name4])
salary1,salary2,salary3,salary4=input("enter the three employee salaries:").split(",")
salary_list=[]
salary_list.extend([int(salary1),int(salary2),int(salary3),int(salary4)])
for employee in employee_names:
    for salary in salary_list:
        print(employee,salary)
for i, name in enumerate(employee_names):
    print(i, name)
    #searching employee name
search_name= input(" enter the search name")
if search_name in employee_names:
    print("employee name found")
else:
    print("employee name not found")
avgr= sum(salary_list)/len(salary_list)
total_salary=sum(salary_list)
print("total salary:",total_salary)
print("average salary:",avgr)
print("highest salary:",max(salary_list))
print("lowest salary:",min(salary_list))
#employee grading
if total_salary>40000:
    print("EMPLOYEE GRADE:A")
elif(total_salary>30000 and total_salary<=40000):
    print(" EMPLOYEE GRADE:B")
elif(total_salary>20000 and total_salary<=30000):
    print(" EMPLOYEE GRADE:C")
else:
    print(" EMPLOYEE GRADE:D")



    