marks = float(input("Enter the marks of the student: "))

if marks >= 90:
  print("grade A")
elif marks >= 80:
     print("grade B")
elif marks >= 70:
    print("grade C")
elif marks >= 60:
     print("grade D")
else:
    print("fail")
    
# Take number of subjects
num_subjects = int(input("Enter the number of subjects: "))

# Initialize total marks
total_marks = 0

# Get marks for each subject
for i in range(num_subjects):
    marks = float(input(f"Enter marks for subject {i+1}: "))
    total_marks += marks

# Calculate average
average = total_marks / num_subjects
print(f"Average Marks: {average:.2f}")

# Determine grade based on average
if average >= 90:
    print("Grade A")
elif average >= 80:
    print("Grade B")
elif average >= 70:
    print("Grade C")
elif average >= 60:
    print("Grade D")
else:
    print("Fail")
