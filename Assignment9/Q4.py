#Write a program which accepts one number and prints cube of that number.

def cube(No1):
    result = 0
    result = No1 * No1 * No1
    return result


def main():
    No1 = int(input("Enter First Number:"))
    ans = cube(No1)
    print("The cube of given number is:",ans)

if __name__ == "__main__":
    main()
