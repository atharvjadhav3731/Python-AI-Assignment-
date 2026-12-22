# Write a lambda function using filter () which accepts a list of numbers 
# and returns a list of numbers divisible by both 3 and 5.

Divisible = lambda A : A % 5 == 0 and A % 3 == 0

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(int(input()))

    FData = list(filter(Divisible,Data))
    print("Filtered Data is : ",FData)

if __name__ == "__main__":
    main()