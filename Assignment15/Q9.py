#Q9 - Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

ProductList = lambda data: reduce(lambda x, y: x * y, data)

def main():
    data = []
    print("Enter the elements:")

    for i in range(3):
        no = int(input())
        data.append(no)

    res = ProductList(data)
    print("Product of all elements is:", res)

if __name__ == "__main__":
    main()
