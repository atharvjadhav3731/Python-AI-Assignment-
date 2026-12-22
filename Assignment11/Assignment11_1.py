# Write a program which accepts one number and checks whether it is prime or not.
def ChkPrime(no):
    if no <= 1:
        return False
    
    bFlag = True
    for i in range(2,int(no ** 0.5)+1):
        if(no % i == 0):
            bFlag = False
            break
    return bFlag

def main():
    no = int(input("Enter number : "))
    ans = ChkPrime(no)
    print("Prime Number" if ans else "Not a Prime Number")

if __name__ == "__main__":
    main()