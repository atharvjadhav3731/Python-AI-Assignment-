# Write a program which accepts one number and prints sum of digits.
def DigitSum(no):
    no = abs(no)
    iSum = 0
    while(no != 0):
        iSum = iSum + no % 10
        no = no // 10
    return iSum

def main():
    no = int(input("Enter number : "))
    ans = DigitSum(no)
    print("Digit sum is : ",ans)

if __name__ == "__main__":
    main()