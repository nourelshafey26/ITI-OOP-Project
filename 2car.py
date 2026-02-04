class Car:
    #Defining Attributes
    def __init__(self,name , feulRate , Velocity):
        self.name = name
        self.feulRate = feulRate
        self.Velocity = Velocity
        
    #Run Method
    def run(self, velocity , distance):
        self.Velocity = velocity
        feulConsumption = (distance / 10)* 10
        self.feulRate -= feulConsumption
        
        if self.feulRate <= 0:
            remain = distance 
            self.stop(remain)
        else :
            self.stop(0)
            
    #Stop Method
    def stop(self, remain):
        if remain > 0:
            print(f"The car stopped with {remain} km remaining")
        else:
            print("The car arrived successfully")
    