#Q8 - Write a lambda function which accepts two numbers and returns addition.

Addition = lambda no1,no2 : no1 + no2

def main():

    no1 = int(input("Enter the first number:"))
    no2 = int(input("Enter the second number:"))
    res1 = Addition(no1,no2)
    print("Addition is:",res1)



if __name__ == "__main__":
    main()
