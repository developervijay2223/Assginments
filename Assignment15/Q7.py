#Q7 - Write a lambda function using filter() which accepts a list of strings and returns the list of strings having length greater than 5.

StringList = lambda data: list(filter(lambda x: len(x) > 5, data))

def main():
    data = []
    print("Enter the strings:")

    for i in range(3):
        word = input()
        data.append(word)

    res = StringList(data)
    print("Strings having length greater than 5:", res)

if __name__ == "__main__":
    main()
