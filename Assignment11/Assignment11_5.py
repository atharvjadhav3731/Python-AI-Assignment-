# Write a program which accepts one number and checks whether it is palindrome or not.
def ChkPalindrome(no):
    if(no < 0):
        return False
    
    original_no = no
    ans = 0
    while(no != 0):
        ans = 10 * ans + no % 10
        no = no // 10

    return ans == original_no

def main():
    no = int(input("Enter number : "))
    ans = ChkPalindrome(no)
    print("Is a Palindrome" if ans else "Is not a Palindrome")

if __name__ == "__main__":
    main()