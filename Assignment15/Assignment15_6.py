# Write a lambda function using reduce () which accepts a list of numbers and returns the minimum element.

from functools import reduce

Minimum = lambda A,B : A if A < B else B

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    RData = reduce(Minimum,Data)
    print("Reduced Data is : ",RData)

if __name__ == "__main__":
    main()