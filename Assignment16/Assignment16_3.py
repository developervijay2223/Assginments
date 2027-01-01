#Q3. Write a program which contains one function named as Add() which accept two numbers from user and return addition of that two numbers.
#Input 11 5 Output : 16

def Add(no1,no2):
    result = 0
    result = no1 + no2

    return result

def main():
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second number:"))
    ans = Add(no1,no2)
    print (ans)
  

if __name__ == "__main__":
    main()
