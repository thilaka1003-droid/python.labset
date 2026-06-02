class Employee:
    def __init__(self,name,employee_id,department,salary):
        self.name=name
        self.employee_id=employee_id
        self.department=department
        self.salary=salary

    def display(self):
        print("Name:",self.name)
        print("Employee_id",self.employee_id)
        print("salary",self.salary)
        print("Employee deaptrment",self.department)
        print("------------------")

    def increment(self,amount):
        self.salary+=amount
    
e1=Employee("Thilak",101,"IT",1000)
e2=Employee("likkhith",202,"HR",10000)

e=[e1,e2]
print("bEfote update Employee deatils")
print("------------------------------")
for employe in e:
    employe.display()

dept=input("Enter department to upadate")
amount=int(input("Enter amount to increment"))

for emp in e:
    if emp.department==dept:
        emp.increment(amount)
print("After update Employee deatils")
print("------------------------------")
for emp in e:
    emp.display()
