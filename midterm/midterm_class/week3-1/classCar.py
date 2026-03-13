class Car:
    def __init__(self, model='', color='', speed=0):
        self.__model=model
        self.__color=color
        self.__speed=speed
    def drive(self):
        pass
    def printCar(self):
        print(f'모델: {self.__model}, 색깔: {self.__color}, 속도: {self.__speed}')
    def getModel(self): return self.__model
    def getColor(self): return self.__color
    def getSpeed(self): return self.__speed

    def setModel(self, value): self.__model=value
    def setColor(self, value): self.__color=value
    def setSpeed(self, value): self.__speed=value

class NewCar(Car):
    def drive(self):
        self.setSpeed(100)
    def upSpeed(self, value):
        speed = self.getSpeed()+value
        self.setSpeed(speed)
    def downSpeed(self, value):
        speed = self.getSpeed()-value
        self.setSpeed(speed)

myCar = NewCar('iClickseo', 'white', 0)
myCar.printCar()
myCar.drive()
print(myCar.getSpeed())
myCar.upSpeed(10)
print(myCar.getSpeed())
myCar.downSpeed(10)
print(myCar.getSpeed())