student=["a","b","c","d","e"]
roll=[1,2,3,4,5]

dict={student:roll for student,roll in zip(student,roll)}
print(dict)