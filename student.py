def calculategrade(marks):
    if marks>=90:
        return "A"
    elif marks>=75:
        return "B"
    elif marks>=50:
        return "C"
    else:
        return "fail"






def StudentManagment():
    Name="sanju"
    Roll_no="9"
    print("Student name:",Name)
    print("Student Roll_no:",Roll_no)
StudentManagment()
print("Grade:",calculategrade(int(input("Enter the marks\t"))))
