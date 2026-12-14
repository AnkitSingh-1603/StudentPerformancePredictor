name = input("Enter Student Name: ")

math = int(input("Math Marks: "))
science = int(input("Science Marks: "))
english = int(input("English Marks: "))

average = (math + science + english) / 3

print("\nStudent Name:", name)
print("Average Marks:", average)

if average >= 90:
    print("Performance: Excellent")
elif average >= 75:
    print("Performance: Good")
elif average >= 50:
    print("Performance: Average")
else:
    print("Performance: Needs Improvement")
