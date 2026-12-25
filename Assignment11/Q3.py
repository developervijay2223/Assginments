#Q3 - Write a program which accepts one number and prints sum of digits.
#Input : 123
#Output : 6

def sumOfCount(no):
    if(no == 0):
        return 0

    if(no < 0):
        no = -no

    sum = 0

    while no > 0:
        result = no % 10
        sum += result
        no //= 10

    return sum


def main():

    no = int(input("Enter the number:"))
    res = sumOfCount(no)
    print("The sum is:", res)


if __name__ == "__main__":
    main()
