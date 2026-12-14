import numpy as np
students = np.array(['sneha','priya','kamla','vimla'])
print(students)

marks=np.array([
 [78,85,94,82],
 [64,82,28,16],
 [36,28,10,34], 
 [25,38,49,90]
])

#students wise average 
sub_avg=marks.mean(axis=1)
print(sub_avg)

#students requiring academic support
at_risk = students[sub_avg < 65]
print(at_risk)

#Number of failed students
failed=(marks<40).sum(axis=1)
print(failed)

#highest marks in each subject
highest = marks.max(axis=0)
print(highest)
hig=marks.max(axis=1)
print(hig)

#add 5 grace marks without allowing any marks
updated_marks=np.clip(marks+5,0,100)
print("original marks:",marks)
print("Updated marks:",updated_marks)