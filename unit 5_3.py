class Employee:
    def __init__(self,name,age,salary,gender):
        self.name=name
        self.age=age
        self.salary=salary
        self.gender=gender
    def employee_details(self):
        print("name of employee is:",self.name)
        print("age of employee is:",self.age)
        print("salary of employee is:",self.salary)
        print("Gender of employee is :",self.gender)
e1=Employee("Gourav",21,70000,"Male")
e1.employee_details()
