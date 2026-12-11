class Employee:
    salary = 50000
    increment = 15
    @property
    def salaryafterincrement(self):
        return (self.salary + self.salary*(self.increment/100)) 

    @salaryafterincrement.setter
    def salaryafterincrement(self, salary):
        self.increment = ((salary/self.salary)-1)*100

e = Employee()

# print(f'Salary after increment is : {e.salaryafterincrement}')

e.salaryafterincrement = 75000
print(f'Salary after increment is : {e.increment}')
