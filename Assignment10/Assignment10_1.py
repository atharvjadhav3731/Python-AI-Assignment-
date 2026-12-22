# Write a program which accepts one number and prints multiplication table of that number.
def MultiplicationTable(no):
    table = []
    for i in range(1,11,1):
        table.append(no*i)
    return table

def main():
    no = int(input("Enter number : "))
    ans = MultiplicationTable(no)
    print(ans)

if __name__ == "__main__":
    main()