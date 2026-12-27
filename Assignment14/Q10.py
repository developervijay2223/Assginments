#Q10 - Write a lambda function which accepts three numbers and returns largest number.

LargestNumber = lambda no1,no2,no3 : max(no1,no2,no3)

def main():

    no1 = int(input("Enter the first number:"))
    no2 = int(input("Enter the second number:"))
    no3 = int(input("Enter the third number:"))
    res1 = LargestNumber(no1,no2,no3)
    print("LargestNumber is:",res1)


if __name__ == "__main__":
    main()
