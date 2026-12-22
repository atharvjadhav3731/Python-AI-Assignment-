# Write a lambda function which accepts one number and returns True if number is odd otherwise False.
ChkOdd = lambda no : True if (no % 2 != 0) else False

def main():
    no = int(input("Enter number : "))

    ans = ChkOdd(no)
    print("Number is Odd : ",ans)

if __name__ == "__main__":
    main()