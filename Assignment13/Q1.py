#Q1-Write a program which accepts length and width of rectangle and prints area.
def areaOfRect(len,wid):
    res = len * wid
    return res


def main():
    length = float(input("Enter the length:"))
    width = float(input("Enter the width:"))
    res = areaOfRect(length,width) 
    print("Area of Rectangle:",res)

if __name__ == "__main__":
    main()
