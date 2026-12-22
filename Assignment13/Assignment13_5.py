# Write a program which accepts marks and displays grade.

# >= 75     ->      Distinction
# >= 60     ->      First Class
# >= 50     ->      Second Class
# <50       ->      Fail

def DisplayGrade(marks):
    if(marks < 0 or marks > 100):
        print("Invalid marks")
        return

    if(marks >= 75):
        print("Distinction")
    elif(marks >= 60):
        print("First Class")
    elif(marks >= 50):
        print("Second Class")
    else:
        print("Fail")

    
def main():
    marks = float(input("Enter marks : "))
    DisplayGrade(marks)

if __name__ == "__main__":
    main()