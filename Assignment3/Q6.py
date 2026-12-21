#Assignment3_Q6_Data type,memory address and size in bytes
def main():
    print("Enter the value you want:")
    ans = input()
    result1 = type(ans)
    result2 = id(ans)
    result3 = bytes(ans,encoding="utf-8")

    print("Type of value is:",result1)
    print("Memory address of value is:",result2)
    print("Size of value is:",result3)

if __name__ =="__main__":
    main()
