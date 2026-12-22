# Write a lambda function using filter () which accepts a list of numbers and returns the count of even numbers.

ChkEven = lambda A : A % 2 == 0

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    FData = list(filter(ChkEven,Data))
    print("Filtered Data is : ",FData)

    print("Count of even numbers : ",len(FData))

if __name__ == "__main__":
    main()