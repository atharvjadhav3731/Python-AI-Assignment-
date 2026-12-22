# Write a lambda function which accepts two numbers and returns maximum number.
Maximum = lambda A,B : A if A > B else B

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    ans = Maximum(no1,no2)
    print("Maximum number is : ",ans)

if __name__ == "__main__":
    main()