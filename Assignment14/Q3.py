#Q3 - Write a lambda function which accepts two numbers and returns maximum number.

MaxNumber = lambda no1,no2 : no1 if no1>no2 else no2

def main():

    no1 = int(input("Enter the first number:"))
    no2 = int(input("Enter the second number:"))
    res = MaxNumber(no1,no2)
    print("Max number is:",res)


if __name__ == "__main__":
    main()
