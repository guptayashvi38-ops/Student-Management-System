class Student:
    def __init__(self,name,roll_no,phy,chem,math):
        self.__name=name
        self.__roll_no=roll_no
        self.__math=math
        self.__chem=chem
        self.__phy=phy

    @property
    def math(self):
        return self.__math

    @math.setter
    def math(self,marks):
        if 0<=marks<=100:
            self.__math=marks

    @property
    def chem(self):
        return self.__chem

    @chem.setter
    def chem(self,marks):
        if 0<=marks<=100:
            self.__chem=marks

    @property
    def phy(self):
        return self.__phy

    @phy.setter
    def phy(self,marks):
        if 0<=marks<=100:
            self.__phy=marks

    def total(self):
        total=self.__math+self.__chem+self.__phy
        return total

    def percentage(self):
        percentage=(self.total()/300)*100
        return percentage

    def display(self):
        print("Name:",self.__name)
        print("Roll_no:",self.__roll_no)
        print("Total:",self.total())
        print("Percentage:",self.percentage())

s=Student("Naman",101,81,93,79)

while True:
    print("\n1.Display details")
    print("2.Exit")

    try:
        user=int(input("Enter a number:"))

        if user==1:
            s.display()

        elif user==2:
            print("Thankyou!")
            break
        else:
            print("Invalid input")

    except:
        print("Please enter only numbers.")





