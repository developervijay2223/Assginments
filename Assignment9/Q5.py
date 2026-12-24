#Write a program which accepts one number and checks whether it is divisible by 3 and 5
#Input: 15
#Output : Divisible by 3 and 5

def Divisible(no1):
    if(no1%3 == 0 and no1%5 ==0):
        print("Divisible by 3 and 5")

def main():
    no1 = int(input("Enter the number:"))
    Divisible(no1)


if __name__ == "__main__":
    main()
