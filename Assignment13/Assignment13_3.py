# Write a program which accepts one number and checks whether it is perfect number or not.

def ChkPerfect(no):
    if(no <= 0):
        return False
    
    iSum = 0
    for i in range(1,int(no/2)+1):
        if(no % i == 0):
            iSum = iSum + i

    if(iSum == no):
        return True
    else:
        return False

def main():
    no = int(input("Enter number : "))
    ans = ChkPerfect(no)
    print("Is a perfect number" if ans else "Is not a perfect number")

if __name__ == "__main__":
    main()