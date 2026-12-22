# Write a program which accepts one number and checks whether it is divisible by 3 and 5
def ChkDivisible(no):
    if((no % 3 == 0) and (no % 5 == 0)):
        return True
    else:
        return False


def main():
    no = int(input("Enter number : "))
    ans = ChkDivisible(no)
    print("Divisible by 3 & 5" if ans else "Not Divisible by 3 & 5")

if __name__ == "__main__":
    main()