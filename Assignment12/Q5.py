#Q5- Write a program which accepts which accepts one number and prints that many number in reverse order.
#Input : 5
#Output : 5 4 3 2 1

def endingFrom(no):
    for i in range(no,0,-1):
        print(i, end=" ")

def main():
    no = int(input("Enter the number:"))
    endingFrom(no)  

if __name__ == "__main__":
    main()
