# Write a lambda function using filter () which accepts a list of strings 
# and returns a list of strings having length greater than 5.

ChkLength = lambda A : len(A) > 5

def main():
    Data = []

    size = int(input("Enter size of list : "))
    print("Enter elements of list : ")

    for i in range(size):
        Data.append(input())

    FData = list(filter(ChkLength,Data))
    print("Filtered Data is : ",FData)

if __name__ == "__main__":
    main()