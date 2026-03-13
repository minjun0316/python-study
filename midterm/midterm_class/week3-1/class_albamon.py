# 상위 클래스: Person
class Person:
    def __init__(self, name="", age=0):
        self.__name = name
        self.__age = age

    def printPerson(self):
        print(f"이름: {self.__name}, 나이: {self.__age}")

    def getName(self):
        return self.__name


# Student 클래스
class Student(Person):
    def __init__(self, name="", age=0, aYear=0, gYear=0):
        super().__init__(name, age)
        self.__admissionYear = aYear
        self.__graduationYear = gYear

    def printStudent(self):
        self.printPerson()
        print(f"입학 년도: {self.__admissionYear}")
        print(f"졸업 년도: {self.__graduationYear}")

    def welcomeAdmission(self):
        print(f"{self.getName()}님 {self.__admissionYear}년 입학을 축하드립니다.")

    def welcomeGraduation(self):
        print(f"{self.getName()}님 {self.__graduationYear}년 졸업을 축하드립니다.")


# Worker 클래스
class Worker(Person):
    def __init__(self, name="", age=0, time=0):
        super().__init__(name, age)
        self.__workingTime = time

    def printWorker(self):
        self.printPerson()
        print(f"작업 시간: {self.__workingTime}")


# 다중 상속 클래스: Albamon
class Albamon(Student, Worker):
    def __init__(self, name="", age=0, aYear=0, gYear=0, time=0):
        Student.__init__(self, name, age, aYear, gYear)
        Worker.__init__(self, name, age, time)

    def printAlbamon(self):
        self.printPerson()
        print(f"입학 년도: {self._Student__admissionYear}")
        print(f"졸업 년도: {self._Student__graduationYear}")
        print(f"작업 시간: {self._Worker__workingTime}")


# 실행부: 입력 예시에 맞게 객체 생성
aPerson = Person('교수님', 100)
aPerson.printPerson()
print(aPerson.__dict__)
print()

bStudent = Student('나야나', 25, 2022, 2026)
bStudent.printStudent()
bStudent.welcomeAdmission()
bStudent.welcomeGraduation()
print(bStudent.__dict__)
print()

cWorker = Worker('강우하', 50, 100)
cWorker.printWorker()
print(cWorker.__dict__)
print()

dAlbamon = Albamon('강민준', 20, 2024, 2028, 120)
dAlbamon.printAlbamon()
print(dAlbamon.__dict__)

print(Albamon.mro())

type(dAlbamon)