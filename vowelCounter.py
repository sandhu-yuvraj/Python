# Counts the vowels in the text entered.
text = str(input("Enter text: "))
count = 0
for ch in text:
    if ch in "aeiouAEIOU":
        count += 1
print("Number of vowels:", count)
