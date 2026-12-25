#Write a program which accepts marks and display grade.
#Condition Example:
# - >=75 > Distinction
# - >=60 > First Class
# - >=50 > Second Class
# - >50 > Fail

def resultMarks(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 65 and marks <75:
        print("First Class")
    elif marks >=50 and marks <65:
        print("Second Class")
    else:
        print("Fail") 

         
def main():
    marks = int(input("Enter the Marks:"))
    resultMarks(marks)
if __name__ =="__main__":
    main()
