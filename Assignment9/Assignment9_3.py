# Write a program which accepts one number and prints square of that number.

def Square(no):
    return no*no

def main():
    no = int(input("Enter number : "))
    ans = Square(no)
    print("Square is : ",ans)

if __name__ == "__main__":
    main()