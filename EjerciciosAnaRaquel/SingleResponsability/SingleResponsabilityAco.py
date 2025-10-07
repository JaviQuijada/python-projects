

class Engine:
    def __init__(self):
        pass

    def getRPM(sef):
        return 300
    

class Vehicle:
    def __init__(self, name, speed):
        self._name = name 
        self._speed = speed
        self._engine = Engine()

    def getName(self):
        return self._name

    def getEngineRPM(self):
        return self._engine.getRPM()

    def getMaxSpeed(self):
        return self.speed

    def printInfo(self):
        print(
            "Vehicle: {}, Max Speed: {}, RMP: {}".format(
                self._name, self._speed, self._engine.getRPM()
            )
        )    
            
if __name__ == "__main__":
    vehicle = Vehicle("car", 200)
    vehicle.printInfo()            