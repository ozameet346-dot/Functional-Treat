marks=[25,32,50,65,66,78,92,98,85,87,77,60,50,94,100,84,58,44,37,99]



print("total number of student :", len(marks))
print("highest marks :", max(marks))
print("lowest marks:", min(marks))
print("average of numbers :",sum(marks)/20)
print("passed students :",all(marks))



passed=0
failed=0
fullmarks=0

for mark in marks:
        if(mark>=40):
            passed+=1

        else:
              failed+=1

        if(mark==100):
              fullmarks+=1


print("passed students :",passed )
print("failed students :",failed)
print("srudents who got 100 marks :",fullmarks)

print("pass percentage :",passed/20)


print("students in accending order :",sorted(marks))
print("students in reverse order :",sorted(marks,reverse=True))

shivam=int(input("enter your marks"))

if shivam in marks:
      print("available in list :",shivam)

else:
      print("this mark is not in list")


a=0
b=0
c=0
d=0
e=0
f=0


if(mark>=40):


for mark in marks:
 if (mark>=90):
     a+=1
 elif (mark>=80):
     b+=1
 elif (mark>=70):
     c+=1
 elif (mark>=60):
     d+=1   
 elif (mark>=50):
     e+=1
 elif (mark>=40):
     f+=1


print("Grade A student :",a)
print("Grade B student :",b)
print("Grade C student :",c)
print("Grade D student :",d)
print("Grade E student :",e)
print("Grade F student :",f)