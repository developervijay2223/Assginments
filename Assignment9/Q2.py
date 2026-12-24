#Q2 -Write a program which contains one function chkGreater() that accepts two numbers and print the greater number. 
def chkGreater(No1,No2):
    if (No1>No2):
        print("The Greater number is:",No1)
    else:
        print("The Greater Number is:",No2)


def main():
    No1 = int(input("Enter First Number:"))
    No2 = int(input("Enter Second Number:"))
    chkGreater(No1,No2)

if __name__ == "__main__":
    main()
