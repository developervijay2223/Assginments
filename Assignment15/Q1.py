#Q1 - Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

SquareOfList = lambda data: list(map(lambda no: no * no, data))


def main():
    data = list()
    print("Enter the elements:")

    for i in range(4):
        no = int(input())
        data.append(no)

    res = SquareOfList(data)
    print("Sqaure is:",res)


if __name__ == "__main__":
    main()
    
