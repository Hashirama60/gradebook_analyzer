"""
Mini Project Assignment: GradeBook Analyzer
Name: Ankit Kumar
Roll no: 2501730109
Date: 16 november 2025
"""


print("<-----------Welcome fellow problem solver---------------->")
# Option for Manual Entry is 0
# Option for Loading a .csv file is 1

option = int(input("Enter your option: "))
Data ={}
if option == 1:
    print("Data Entered via a .csv file")
else:
    entry =1
    while entry==1:
        student_name = input("Enter Student Name: ")
        student_marks = int(input("Enter Student Marks: "))
        Data[student_name] = student_marks
        entry= int(input("Enter 1 to continue or 0 to exit: "))

    print(Data)

# Statistical Analysis Functions

def calculate_average(nums):
    average = 0
    total = 0
    for mark in nums:
        total = total + mark
        average= total/len(nums)
    return average

def calculate_median(nums):
    nums = sorted(nums)
    n = len(nums)
    if n == 0:
        return None  # or raise an error
    mid = n // 2
    # If number of elements is odd
    if n % 2 == 1:
        return nums[mid]
    else:
        # Even → average of the two middle values
        return (nums[mid - 1] + nums[mid]) / 2


def find_max_score(nums):
    maximum = 0
    for n in nums:
        if n > maximum:
            maximum = n
    return maximum


def find_min_score(nums):
    minimum = 1000
    for n in nums:
        if n < minimum:
            minimum = n

    return minimum

marks = list(Data.values())
name = list(Data.keys())


print("the average marks of students is:",calculate_average(marks))
print("the median marks of students is:",calculate_median(marks))
print("the maximum marks of students is:",find_max_score(marks))
print("the minimum marks of students is:",find_min_score(marks))


# Assign Grade to Students based on their marks.

grades ={}
A = 0
B = 0
C = 0
D = 0
F = 0
for i in range(0,len(name)):
    mark = marks[i]
    if mark >= 90:
        grades[name[i]] = "A"
        A = A + 1
    elif  80 <= mark < 90:
        grades[name[i]] = "B"
        B = B + 1
    elif 70 <= mark < 80:
        grades[name[i]] = "C"
        C = C + 1
    elif 60 <= mark < 70:
        grades[name[i]] = "D"
        D = D + 1

    else:
        grades[name[i]] = "F"
        F = F + 1

print(grades)
print("A:\t",A)
print("B:\t",B)
print("C:\t",C)
print("D:\t",D)
print("F:\t",F)

# Pass/Fail Filter With List Comprehension

students=list(Data.items())

passed_students =[name for name,score in students if score>=40]
failed_students = [name for name,score in students if score<40]

print("Number of passed students:", len(passed_students))
print("Passed students:", passed_students)

print("Number of failed students:", len(failed_students))
print("Failed students:", failed_students)


# Results Table and User Loop.


print("Name\tMarks\tGrade")
print("----------------------------")

for name in Data:
    marks = Data[name]
    grade = grades.get(name, "N/A")
    print(f"{name:}\t{marks:}\t{grade}")









