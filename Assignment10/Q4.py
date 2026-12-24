#% is the modulus operator.
#It gives the remainder.
#If a number is divided by 2 and the remainder is 0, it is an even number.

#Write a program which accepts one number and prints all even numbers till that number.
#Input : 10
#Output: 2 4 6 8 10
def EvenNumber(no1):

    for i in range(1,no1+1):
        if i % 2 == 0:
            print(i, end=" ")

def main():
    no1 = int(input("Enter the number:"))
    EvenNumber(no1)


if __name__ == "__main__":
    main()
