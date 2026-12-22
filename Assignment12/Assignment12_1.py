# Write a program which accepts one character and checks whether it is vowel or consonant.
def ChkVowel(ch):

    if ( ch == 'a' or ch == 'A' or 
        ch == 'e' or ch == 'E' or 
        ch == 'i' or ch == 'I' or 
        ch == 'o' or ch == 'O' or 
        ch == 'u' or ch == 'U'):
        return True
    else:
        return False
    
def main():
    ch = input("Enter character : ")

    if(len(ch) == 1 and ch.isalpha()):      #checks the string is single character and alphabet or not
        ans = ChkVowel(ch)
        print("Is a Vowel" if ans else "Is a consonant")

if __name__ == "__main__":
    main()