#Q8 - Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

DivisibleList = lambda data: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, data))

def main():
    data = []
    print("Enter the elements:")

    for i in range(5):
        no = int(input())
        data.append(no)

    res = DivisibleList(data)
    print("Numbers divisible by 3 and 5:", res)

if __name__ == "__main__":
    main()
