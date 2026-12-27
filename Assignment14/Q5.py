#Q5 - Write a lambda function which accepts one number and returns True if number is even otherwise False.

EvenNumber = lambda no : True if(no % 2 == 0) else False

def main():
    no = int(input("Enter the number:"))
    res = EvenNumber(no);
    print(res)


if __name__ == "__main__":
    main()
