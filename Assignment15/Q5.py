#Q5 - Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

MaxList = lambda data: reduce(lambda x, y: x if x > y else y, data)

def main():
    data = []
    print("Enter the elements:")

    for i in range(3):
        no = int(input())
        data.append(no)

    res = MaxList(data)
    print("Maximum element is:", res)

if __name__ == "__main__":
    main()
