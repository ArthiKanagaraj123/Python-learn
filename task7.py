word=input("Enter the word: ")
rev=word[::-1]
if word==rev:
    print(word,"is a Palindrome")
else:
    print(word,"is not a Palindrome")
