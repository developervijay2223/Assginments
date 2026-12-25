#Write a program which accepts one number and prints revers of that number.
#Input : 123
#Output : 321

def reverseNum(no):
    rev = ''
    for ch in str(no):
        rev = ch + rev
    return rev


def main():

    no = int(input("Enter the number:"))
    res = reverseNum(no)
    print (int(res))

if __name__ == "__main__":
    main()
