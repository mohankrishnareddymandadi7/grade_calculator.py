marks=int(input("Enter your marks:"))
if marks <0 or marks >100:
    print("Invalid marks! Please enter marks between 0 and 100")
elif marks >=90:
    print("Grade:Outstanding")
elif marks >= 80:
    print("Grade:A")
elif marks >=70:
    print("Grade:B")
elif marks >=55:
    print("Grade:C")
elif marks >=40:
    print("Grade:P")
else:
    print("Grade:F")