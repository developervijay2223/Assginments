#Q1-Write a program which accepts one character and check whether it is vowel or consonant.
#Input : a
#Output : Vowel

def checkOwel(ch):
    if len(ch) == 1 and ch.isalpha():
        if ch in "aeiou":
            print("Vowel")
        else:
            print("Consonant")
    else:
        print("Please at least one character")    


def main():

    ch = input("Enter the character:").strip().lower()
    res = checkOwel(ch)

if __name__ == "__main__":
    main()
