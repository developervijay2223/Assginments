#Q1_function to accept two number and return their mulitplication

def multiply(a, b):
    return a * b

def main():
    print("Enter the first number:")
    No1 = int(input())

    print("Enter the second number:")
    No2 = int(input())

    result = multiply(No1, No2)

    print("Multiplication of two numbers is:", result)


if __name__ == "__main__":
    main()
