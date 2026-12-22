# Write a lambda function using map () which accepts a list of numbers and returns a list of squares of each number.

Square = lambda A : A*A

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    MData = list(map(Square,Data))
    print("Squared list is : ",MData)

if __name__ == "__main__":
    main()