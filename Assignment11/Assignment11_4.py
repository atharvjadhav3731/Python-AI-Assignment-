# Write a program which accepts one number and prints reverse of that number.
def RevNumber(no):
    isnegative = False
    if(no < 0):
        no = -no
        isnegative = True

    ans = 0
    while(no != 0):
        ans = 10 * ans + no % 10
        no = no // 10

    if (isnegative):
        ans = -ans
    
    return ans

def main():
    no = int(input("Enter number : "))
    ans = RevNumber(no)
    print("Reverse number is : ",ans)

if __name__ == "__main__":
    main()