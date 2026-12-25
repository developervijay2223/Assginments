#Q4 - Write a program which accepts one number and prints binary equivalent.

def decimalNum(no):
    binary = ""
    if no == 0:
        binary = "0"
    else:
        n = no
        while n > 0:
            binary = str(n % 2) + binary
            n //= 2
    return binary        

def main():
    no = int(input("Enter the number:"))
    res = decimalNum(no)
    print("Binary num:",res)
if __name__ == "__main__":
    main()
