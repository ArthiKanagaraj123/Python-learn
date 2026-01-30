val=input("Enter: ")
ch=ord(val)
if ch>=65 and ch<=90:
    print(chr(ch+32))
elif ch>=97 and ch<=122:
    print(chr(ch-32))
elif ch>=0 and ch<=9:
    print("0")
else:
    print("*")
