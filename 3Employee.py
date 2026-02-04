
from Person import Person
from car import Car 
class Employee(Person,Car):
    def __init__(self,name , money,mood,healthRate, id , car , email, salary, distanceToWork):
        super().__init__(name, money,mood, healthRate)
        self.id = id    
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork
    
    #Work Method
    def work(self, hours):
        if hours == 8:
            self.mood = "Happy"
        elif hours < 8:
            self.mood = "Tired"
        else:
            self.mood = "Lazy"  
            
    #Drive Method
    def drive(self,distance,velocity):
        self.car.run(distance,velocity)
        
    #Refuel Method  
    def refuel(self,gasAmount = 100):
        self.car.fuelRate += gasAmount
        if self.car.fuelRate > 100:
            self.car.fuelRate = 100
        
    #Send Email Method
    def sendEmail(self, to , subject , body):   
        print(f"Email sent to {to} with subject '{subject}' and body '{body}'")
        
    

            
    