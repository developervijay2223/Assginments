#Q9 - Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda no1,no2 : no1 * no2

def main():

    no1 = int(input("Enter the first number:"))
    no2 = int(input("Enter the second number:"))
    res = Multiplication(no1,no2)
    print("Multiplication is:",res)



if __name__ == "__main__":
    main()
