#Q2 - Write a program which accepts radius of circle and prints area of circle.

def areaOfCircle(r):
    area = 3.14*r*r
    return area


def main():
    r = float(input("Enter the radius:"))
    res = areaOfCircle(r) 
    print("Area of Circle:",res)

if __name__ == "__main__":
    main()
