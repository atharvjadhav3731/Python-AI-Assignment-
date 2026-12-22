# Write a program which accepts one number and prints all even numbers till that number.
def printeven(no):
    numbers = []
    for i in range(2,no+1,2):
        numbers.append(i)
    return numbers

def main():
    no = int(input("Enter number : "))
    ans = printeven(no)
    print(ans)

if __name__ == "__main__":
    main()