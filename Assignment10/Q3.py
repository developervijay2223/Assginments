#What is factorial?
#Factorial means multiplying a number by all positive integers smaller than it, down to 1.
#For example:
#5!=5×4×3×2×1=120

#Write a program which accepts one number and prints factorial of that number.
#Input: 5
#Output : 120



def Factorial(no1):
    result = 1

    for i in range(1, no1 + 1):
        result = result * i

    print(result)


def main():
    no1 = int(input("Enter the number:"))

    Factorial(no1)


if __name__ == "__main__":
    main()
