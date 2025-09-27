text="Hello World"
vowel="aeiouAEIOU"
count=0
print("Number of vowels found:")
for ch in text:
    if ch in vowel:
        print(ch,end=" ")
        count+=1
print("\nTotal vowels:",count )