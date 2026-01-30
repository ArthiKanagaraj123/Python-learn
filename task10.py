a=input("Enter a String: ")
count=0
count1=0
count2=0
count3=0
for i in a:
    if i>='A' and i<='Z':
        count+=1
    elif i>='a'and i<='z':
        count1+=1
    elif i>='0' and i<='9':
        count2+=1
    else:
        count3+=1
if count>count1 and count>count2 and count>count3:
    print(count,"Uppercase is Highest")
elif count1>count and count1>count2 and count1>count3:
    print(count1,"Lowercase is Highest")
elif count2>count and count2>count1 and count2>count3:
    print(count2,"Number is Highest")
else:
    print(count3,"Special Character is Highest")
