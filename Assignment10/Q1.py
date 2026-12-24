#Write a program which accepts one number and prints multiplication table of that number.
#Input: 4
#Output:
#4 8 12 16 20 24 28 32 36 40

def MultiplicationTable(no1):
    result = 0
    for i in range(1,11,1):
        result = no1 * i
        print(result, end=" ")

def main():
    no1 = int(input("Enter the number:"))

    MultiplicationTable(no1)

if __name__ == "__main__":
    main()
