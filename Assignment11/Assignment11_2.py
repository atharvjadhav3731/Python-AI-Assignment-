# Write a program which accepts one number and prints count of digits in that number.
def CountDigits(no):
    if(no == 0):
        return 1

    no = abs(no)    # converts no to positive
    
    iCount = 0
    while(no != 0):
        iCount = iCount + 1
        no = no // 10
    return iCount

def main():
    no = int(input("Enter number : "))
    ans = CountDigits(no)
    print("Number of digits is : ",ans)

if __name__ == "__main__":
    main()