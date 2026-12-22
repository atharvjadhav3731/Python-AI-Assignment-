# Write a program which accepts radius of circle and prints area of circle.
from math import pi

def CircleArea(radius):
    print("Area of Circle is : ",pi  * radius * radius)

def main():
    r = float(input("Enter radius : "))

    CircleArea(radius=r)

if __name__ == "__main__":
    main()