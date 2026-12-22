# Write a program which accepts one number and prints that many numbers starting from 1.
def Display(no):
    for i in range(1,no+1,1):
        print(i ,end="\t")
    print()

def main():
    no = int(input("Enter number : "))

    Display(no)

if __name__ == "__main__":
    main()