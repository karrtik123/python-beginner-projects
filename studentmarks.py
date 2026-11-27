print("======= STUDENT MARKS MANAGEMENT SYSTEM =======")
name = input("enter your name:")
roll_no  = input("enter your roll no")
#take subject marks
english = float(input("enter english marks"))
math = float(input("enter math marks"))
science = float(input("enter science marks"))
computer = float(input("enter computer marks"))
punjabi = float(input("enter punjabi marks"))
#calculate total marks
total = english+math+science+computer+punjabi
#calculate percentage
percentage = (total/500)*100
#calculate result
if english<33 or math<33 or science<33 or computer<33 or punjabi<33:
    grade = "f"
    result = "fail"
elif percentage>=90:
    grade = "A+"
    result = "pass"
elif percentage>=80:
    grade = "A"
    result = "pass"
elif percentage>=70:
    grade = "b"
    result = "pass"
elif percentage>=60:
    grade = "c"
    result = "pass"
elif percentage>=40:
    grade = "d"
    result = "pass"
else:
    grade = "f"
    result = "fail"
#display result
print("\n=============student report card==============")

print("student name",name)
print("roll number ",roll_no)
print("_"*50)
print("english marks",english)
print("math marks",math)
print("science marks",science)
print("computer marks",computer)
print("punjabi marks",punjabi)
print("____________________________________________")
print("total markss:",total)
print("percentage:",percentage)
print("grade:",grade)
print("result:",result)
print("=============================================================")