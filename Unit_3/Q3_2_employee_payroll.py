# Unit 3 - Q3.2: Employee payroll using inheritance
class Employee:
    def __init__(self, emp_id, name, department):
        self.emp_id,self.name,self.department=emp_id,name,department
    def salary(self): raise NotImplementedError
    def show(self): print(self.emp_id,self.name,self.department,f"Rs.{self.salary():.2f}")
class FullTime(Employee):
    def __init__(self,*args,basic,hra,da,bonus):
        super().__init__(*args); self.basic,self.hra,self.da,self.bonus=basic,hra,da,bonus
    def salary(self): return self.basic+self.hra+self.da+self.bonus
class PartTime(Employee):
    def __init__(self,*args,rate,hours):
        super().__init__(*args); self.rate,self.hours=rate,hours
    def salary(self): return self.rate*self.hours
class Intern(Employee):
    def __init__(self,*args,stipend,attendance):
        super().__init__(*args); self.stipend,self.attendance=stipend,attendance
    def salary(self): return self.stipend*self.attendance
staff=[FullTime("E01","Aarav","IT",basic=30000,hra=8000,da=5000,bonus=3000),
       PartTime("E02","Diya","Support",rate=500,hours=60),
       Intern("E03","Kabir","IT",stipend=12000,attendance=.9)]
for person in staff: person.show()
print("Total payroll: Rs.",sum(p.salary() for p in staff))
