#Q2-Write a program which accepts which accepts one number and prints its factors.
#Input : 12
#Output : 1 2 3 4 6 12

def factors(no):
    if(no > 0):
        for i in range(1, no+1):
            if(no % i == 0):
                print(i, end=" ")


def main():
    no = int(input("Enter the number:"))
    factors(no)


if __name__ == "__main__":
    main()
