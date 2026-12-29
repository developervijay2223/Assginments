#Q6 - Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

MinList = lambda data: reduce(lambda x, y: x if x < y else y, data)

def main():
    data = []
    print("Enter the elements:")

    for i in range(3):
        no = int(input())
        data.append(no)

    res = MinList(data)
    print("Minimum element is:", res)

if __name__ == "__main__":
    main()
