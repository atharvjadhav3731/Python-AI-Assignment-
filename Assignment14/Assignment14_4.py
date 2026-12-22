# Write a lambda function which accepts two numbers and returns minimum number.
Minimum = lambda A,B : A if A < B else B

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    ans = Minimum(no1,no2)
    print("Minimum number is : ",ans)

if __name__ == "__main__":
    main()