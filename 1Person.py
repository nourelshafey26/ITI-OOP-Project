class Person :
    #Defining Attributes
    def __init__(self, name, money , mood , HealthRate):
        self.name = name
        self.money = money
        self.mood = mood
        self.HealthRate = HealthRate
        
    # Sleep Method
    def sleep(self, hours):     
        if hours == 7:
            self.mood = "Happy"
        elif hours < 7:
            self.mood = "Tired"
        else:
            self.mood = "Lazy"
        
    # Eat Method
    def eat(self , meals):
        if meals == 3:
            self.HealthRate = "100%"
        elif meals == 2:
            self.HealthRate = "75%" 
        else:
            self.HealthRate = "50%"
            
    # Buy Method
    def buy(self , items):
        self.money -= items * 10    
        return self.money
    
