# Write a lambda function which accepts one number and returns True if divisible by 5.
ChkDivisible = lambda no : True if (no % 5 == 0) else False

def main():
    no = int(input("Enter number : "))

    ans = ChkDivisible(no)
    print("Number is divisible by 5 : ",ans)

if __name__ == "__main__":
    main()