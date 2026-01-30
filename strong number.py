a=["Ram",145]
i=0
while i<len(a):
    if type(a[i])==int:
        num=a[i]
        temp=num
        res=0
        while temp>0:
            ld=temp%10
            j=1
            fact=1
            while j<=ld:
                fact=fact*j
                j+=1
            res+=fact
            temp=temp//10
        if num==res:
            print("Strong number")
        else:
            print("Nothing")
    i+=1

            
