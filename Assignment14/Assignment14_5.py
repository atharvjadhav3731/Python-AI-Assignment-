# Write a lambda function which accepts one number and returns True if number is even otherwise False.
ChkEven = lambda no : True if (no % 2 == 0) else False

def main():
    no = int(input("Enter number : "))

    ans = ChkEven(no)
    print("Number is Even : ",ans)

if __name__ == "__main__":
    main()