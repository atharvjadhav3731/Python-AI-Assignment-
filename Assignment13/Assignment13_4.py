# Write a program which accepts one number and prints binary equivalent.

def BinaryEquivalent(no):
    #filter
    no = abs(no)
    
    if(no == 0):
        return "0"

    binary = ""
    while(no > 0):
        binary = str(no % 2) + binary
        no = no // 2

    return binary
    
def main():
    no = int(input("Enter number : "))
    ans = BinaryEquivalent(no)
    print(ans)          

if __name__ == "__main__":
    main()