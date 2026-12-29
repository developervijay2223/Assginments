#Q4 - Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

AddtionOf = lambda data: reduce(lambda x, y: x + y, data)

def main():
    data = list()
    print("Enter the numbers to add:")
    for i in range(5):
        no = int(input())
        data.append(no)
    res = AddtionOf(data)
    print("The addition is:",res)


if __name__ == "__main__":
    main()
