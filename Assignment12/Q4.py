#Q4 - Write a program which accepts which accepts one number and prints that many number starting from 1.
#Input : 5
#Output : 1 2 3 4 5

def startingFrom(no):
    for i in range(1,no+1):
        print(i, end=" ")

def main():
    no = int(input("Enter the number:"))
    startingFrom(no)  

if __name__ == "__main__":
    main()
