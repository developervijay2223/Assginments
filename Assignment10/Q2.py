#Write a program which accepts one number and prints sum of first N natural numbers.
#Input : 5
#Output : 15

def Sum(no1):
    result = 0

    for i in range(1, no1 + 1):
        result = result + i

    print(result)

def main():
    no1 = int(input("Enter the number:"))
    Sum(no1)

if __name__ == "__main__":
    main()
