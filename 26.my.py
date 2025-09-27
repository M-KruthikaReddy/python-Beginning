text= "Hello world  , Python  is easy "
letters=0
words=0
spaces=0
for ch in text:
    if ch.isalpha():
        letters+=1
    elif ch.isspace():
        spaces+=1
words=len(text.split())
print("Total letters:",letters)
print("Total words:",words)
print("Total spaces:",spaces)