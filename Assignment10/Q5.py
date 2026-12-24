#Q5 - Write a program which accepts one number and prints all odd numbers till that number.

def OddNumbers(no1):

    for i in range(1, no1 + 1):
        if i % 2 != 0:
            print(i, end=" ")


def main():
    no1 = int(input("Enter the number:"))

    OddNumbers(no1)


if __name__ == "__main__":
    main()
