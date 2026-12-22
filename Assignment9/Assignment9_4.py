# Write a program which accepts one number and prints cube of that number.
def Cube(no):
    return no*no*no

def main():
    no = int(input("Enter number : "))
    ans = Cube(no)
    print("Cube is : ",ans)

if __name__ == "__main__":
    main()