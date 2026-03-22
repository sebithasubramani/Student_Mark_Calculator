'''Student Grade Manager
Input marks → calculate average, grade, pass/fail'''
name=input("Enter a Name of a Student:")
t=int(input("Enter a Tamil Subject Mark:"))
e=int(input("Enter a English Subject Mark:"))
m=int(input("Enter a Maths Subject Mark:"))
sci=int(input("Enter a Science Subject Mark:"))
soc=int(input("Enter a Social Subject Mark:"))
add=t+e+m+sci+soc
avg=add/5
print(name,"Average is:",avg)
if avg>90 and avg<100:
    print("Grade A+")
    print("The Student",name,"is: Passed")
elif avg>80 and avg<90:
    print("Grade A")
    print("The Student",name,"is: Passed")
elif avg>70 and avg<80:
    print("Grade B")
    print("The Student",name,"is: Passed")
elif avg>60 and avg<70:
    print("Grade C")
    print("The Student",name,"is: Passed")
elif avg>50 and avg<60:
    print("Grade D")
    print("The Student",name,"is: Passed")
else:
    print("Grade E")
    print("The Student",name,"is: Failed")
