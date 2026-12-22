# Write a lambda function using filter () which accepts a list of numbers and returns a list of odd numbers.

ChkOdd = lambda no : True if (no % 2 == 1) else False

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    FData = list(filter(ChkOdd,Data))
    print("Filtered list is : ",FData)

if __name__ == "__main__":
    main()