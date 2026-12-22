# Write a program which accepts one number and prints that many numbers in reverse order.
def DisplayReverse(no):
    for i in range(no,0,-1):
        print(i ,end="\t")
    print()

def main():
    no = int(input("Enter number : "))

    DisplayReverse(no)

if __name__ == "__main__":
    main()