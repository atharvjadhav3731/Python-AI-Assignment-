# Write a program which contains one function ChkGreater () that accepts two numbers and prints the greater number.

def ChkGreater(no1,no2):
    if(no1 == no2):
        print("Both are same")
        return

    if(no1 > no2):
        print(no1,"is greater")
    else:
        print(no2,"is greater")

def main():
    ChkGreater(10,11)

if __name__ == "__main__":
    main()