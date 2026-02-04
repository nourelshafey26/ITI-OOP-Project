from car import Car
from Employee import Employee
from Office import Office

#Car Instances
car1 = Car("Fiat128", 100, 60)

#Employee Instances
emp1 = Employee("Samy", 1000, "Tired",100, 1,car1, "samy@iti.com",3000,20)

#Office Instance
office = Office("ITI Smart Village")

#Hiring Employee
office.hire(emp1)

#Employee Drives to Work
emp1.drive(20, 60)

#Check Lateness
is_late = office.check_lateness(1, 8.5)

#Print Results
print("MOOD:", emp1.mood)
print("FUEL RATE:", emp1.car.feulRate)
print("SALARY:", emp1.salary)
