s=input('Enter string')
has_special=False
for ch in s:
    if ('A'<=ch<='Z' or 'a'<=ch<='z' or '0'<=ch<='9' ):
        has_special=False
        continue
    else:
        has_special=True
        break
if has_special==True:
    print("String has special characters")
else:
    print("No special characters")

