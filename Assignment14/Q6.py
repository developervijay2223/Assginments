#Q6 - Write a lambda function which accepts one number and returns True if number is odd otherwise False.

OddNumber = lambda no : False if(no % 2 == 0) else True

def main():
    no = int(input("Enter the number:"))
    res = OddNumber(no);
    print(res)


if __name__ == "__main__":
    main()
