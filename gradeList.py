#Takes marks of 5 subjects as input and predicts the grade using lists.
marks = []
for i in range(5):
    m = int(input("Enter marks: "))
    marks.append(m)
s = sum(marks)
n = len(marks)
avg = s/n
print ("Average Score:" , avg)
mn = min(marks)
mx = max(marks)
print ("Minimum Marks:" , mn)
print ("Maximum Marks:" , mx)
if avg>=90:
    grade = "A"
elif avg>=75:
    grade = "B"
elif avg>= 60:
    grade = "C"
else:
    grade = "D"
print("Grade:" , grade)