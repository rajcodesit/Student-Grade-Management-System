name= input("enter student name:")
marks1 = int(input("enter marks for subject 1:"))
marks2 = int(input("enter marks for subject 2:"))
marks3 = int(input("enter marks for subject 3:"))

total_marks = (marks1+marks2+marks3)
average_marks= (total_marks/3)

if average_marks >= 90:
  grade="excellent"
elif average_marks >= 75:
  grade="good"
elif average_marks >= 60:
  grade="average"
elif average_marks >= 40:
  grade="below average"
else:
  grade="poor"

print("student name:", name)
print("total marks:", total_marks)
print("average marks:", average_marks)
print("grade:", grade)

n = int(input("enter numbe of students:"))

for i in range(n):
  
  print("\n  student",i+1)
  
  name= input("enter name:")
  m1= int(input("marks 1:"))
  m2= int(input("marks 2:"))
  m3= int(input("marks 3:"))
  total = m1 +m2+m3
  avg= total/3

  if average_marks >= 90:
     grade="excellent"
  elif average_marks >= 75:
     grade="good"
  elif average_marks >= 60:
     grade="average"
  elif average_marks >= 40:
     grade="below average"
  else:
     grade="poor"

  print("\nname:", name, "\ntotal marks:", total, "\naverage marks:", avg, "\ngrade:",grade)