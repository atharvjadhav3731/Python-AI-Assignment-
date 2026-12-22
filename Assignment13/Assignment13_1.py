# Write a program which accepts length and width of rectangle and prints area.
def RectangleArea(length,width):
    print("Area of Rectangle is : ",length*width)

def main():
    l = float(input("Enter length : "))
    w = float(input("Enter width : "))

    RectangleArea(length=l,width=w)

if __name__ == "__main__":
    main()