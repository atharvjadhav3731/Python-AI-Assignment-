# Write a lambda function using reduce () which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda A,B : A + B

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    RData = reduce(Addition,Data)
    print("Reduced Data is : ",RData)

if __name__ == "__main__":
    main()