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
