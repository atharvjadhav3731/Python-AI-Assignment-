# Write a program which accepts one number and prints its factors.
def Factors(no):
    factorlist = []
    for i in range(1,no+1):
        if(no % i == 0):
            factorlist.append(i)
    return factorlist
    
def main():
    no = int(input("Enter number : "))
    ans = Factors(no)
    print(ans)

if __name__ == "__main__":
    main()