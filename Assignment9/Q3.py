#Write a program which accepts one number and prints square of that number.
#Input: 5
#Output : 25

def square(No1):
    square = No1 * No1
    print(square)


def main():
    No1 = int(input("Enter First Number:"))
    square(No1)

if __name__ == "__main__":
    main()

####################################

def square(No1):
    result = 0
    result = No1 * No1
    return result


def main():
    No1 = int(input("Enter First Number:"))
    ans = square(No1)
    print(ans)

if __name__ == "__main__":
    main()
