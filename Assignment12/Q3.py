#Q3 - Write a program which accepts which accepts two numbers and prints addition,substraction, multiplication and division.

import ServerForAddition as SFA

def main():
    no1 = int(input("Enter the 1st number:"))
    no2 = int(input("Enter the 2nd number:"))
    sum = SFA.addition(no1,no2)
    sub = SFA.substraction(no1,no2)
    mul = SFA.multiplication(no1,no2)
    div = SFA.division(no1,no2)
    print("Addtion:",sum)  
    print("Substraction:",sub)
    print("Multiplication:",mul)
    print("Division:",div) 
if __name__ == "__main__":
    main()
