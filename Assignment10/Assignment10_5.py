# Write a program which accepts one number and prints all odd numbers till that number.
def printodd(no):
    numbers = []
    for i in range(1,no+1,2):
        numbers.append(i)
    return numbers

def main():
    no = int(input("Enter number : "))
    ans = printodd(no)
    print(ans)

if __name__ == "__main__":
    main()