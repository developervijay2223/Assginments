#Q1 - Write a program which accepts one number and checks whether it is prime or not.
#Input : 11
#Output : Prime Number

def primeCheck(no1):
    if(no1 < 1):
        return False

    for i in range(2,no1,1):
        if(no1 % i == 0):
            return False
        return True


def main():

    no1 = int(input("Enter the number:"))

    res = primeCheck(no1)

    if(res == True):
        print("Prime Number")

if __name__ == "__main__":
    main()
