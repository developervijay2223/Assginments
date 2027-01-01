#Q2. Write a program which contains one function named as ChkNum() which accept one parameter as number. 
#if number is even then it should display "Even Number" otherwise display "Odd number" on console.

def ChkNum(no):
    if(no % 2 == 0):
        print("Even Number")
    else:
        print("Odd Number")

def main():
    no = int(input("Enter the number:"))
    res = ChkNum(no);
    return

if __name__ == "__main__":
    main()
