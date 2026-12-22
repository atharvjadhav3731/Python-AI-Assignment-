# Write a lambda function which accepts one number and returns square of that number.

Square = lambda A : A*A

def main():
    no = int(input("Enter number : "))
    ans = Square(no)
    print("Square is : ",ans)

if __name__ == "__main__":
    main()