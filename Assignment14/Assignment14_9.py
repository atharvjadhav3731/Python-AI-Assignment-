# Write a lambda function which accepts two numbers and returns multiplication.
Multiplication = lambda no1,no2 : no1 * no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    ans = Multiplication(no1,no2)
    print("Multiplication is : ",ans)

if __name__ == "__main__":
    main()