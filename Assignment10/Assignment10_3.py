# Write a program which accepts one number and prints factorial of that number.
def Factorial(no):
    fact = 1
    for i in range(1,no+1):
        fact = fact * i
    return fact

def main():
    no = int(input("Enter number : "))
    ans = Factorial(no)
    print("Factorial is ",ans)

if __name__ == "__main__":
    main()