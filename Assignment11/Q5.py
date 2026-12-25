#Q5- Write a program which accepts one number and checks whether it is parlindrome or not.
#Input : 121
#Output : Parlindrome

def palindromeNum(no):
    if no<0:
        return False
    org = no
    rev = 0
    while no > 0:
        digit = no % 10
        rev = (rev * 10) + digit
        no //=10
    return org == rev



def main():

    no = int(input("Enter the number:"))
    res = palindromeNum(no)
    if(res == True):
        print ("Palindrome")
    else:
        print ("Not a Palindrome")

    

if __name__ == "__main__":
    main()
