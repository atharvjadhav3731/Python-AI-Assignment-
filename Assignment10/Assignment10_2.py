# Write a program which accepts one number and prints sum of first N natural numbers.
def Summation(no):
    iSum = 0
    for i in range(no + 1):
        iSum = iSum + i
    return iSum

def main():
    no = int(input("Enter number : "))
    ans = Summation(no)
    print("Summation is ",ans)

if __name__ == "__main__":
    main()