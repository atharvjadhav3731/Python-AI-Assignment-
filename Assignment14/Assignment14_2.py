# Write a lambda function which accepts one number and returns cube of that number.
Cube = lambda A : A*A*A

def main():
    no = int(input("Enter number : "))
    ans = Cube(no)
    print("Cube is : ",ans)

if __name__ == "__main__":
    main()