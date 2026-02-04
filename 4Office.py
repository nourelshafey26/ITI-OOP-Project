class Office:
    employee_count = 0
    def __init__(self,name,employees = []):
        self.name = name
        self.employees = employees
    
    #Get All Employee Method
    def get_all_employees(self):
        return self.employees
    
    #Get Employee Method    
    def get_employee(self, id):
        for emp in self.employees:
            if emp.id == id:
                return emp
        return None
    
    #Hire Method
    def hire(self, employee):
        self.employees.append(employee)
        Office.employee_count += 1
        
    #Fire Method
    def fire(self, id):
        for emp in self.employees:
            if emp.id == id:
                self.employees.remove(emp)
                Office.employee_count -= 1
                return True
        return False
    
    #Deduct Method
    def deduct(self, id,deduction):
        emp = self.get_employee(id)
        if emp:
            emp.salary -= deduction
            if emp.salary < 0:
                emp.salary = 0
            return True
        return False
    
    #Reward Method
    def reward(self, id,reward_amount):
        emp = self.get_employee(id)
        if emp:
            emp.salary += reward_amount
            return True
        return False
    
    #Calculate Late Method
    @staticmethod
    def calculate_lateness(targetHour, moveHour,distance, velocity):
        time = distance / velocity
        arrivalTime = moveHour + time
        return arrivalTime > targetHour
    
    #Check For Lateness
    def check_lateness(self, id, moveHour):
        emp = self.get_employee(id)
        if emp:
            is_late = Office.calculate_lateness(9, moveHour, emp.distanceToWork, emp.car.Velocity)
            if is_late:
                self.deduct(id, 10)  # Deduct amount for lateness
                print(f"Employee {id} is late. Salary deducted.")
            else:
                self.reward(id, 10)  # Reward amount for being on time
                print(f"Employee {id} is on time.")
        