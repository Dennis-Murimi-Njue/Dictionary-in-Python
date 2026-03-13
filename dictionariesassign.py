marks={"Alice":85,"Bob":72,"Charlie":60}
print("initial Dictionary:",marks)
marks["David"]=78
print("Updated Dictionary:",marks)
marks["Bob"]=80
print("Updated Dictionary:",marks)
top_student= max(marks, key=marks.get)
print(top_student)
