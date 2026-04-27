# Program to count words, digits, uppercase and lowercase letters

sentence = input("Enter a sentence: ")

words = 0
digits = 0
upper = 0
lower = 0
in_word = False

for ch in sentence:
    # Count digits
    if ch >= '0' and ch <= '9':
        digits += 1

    # Count uppercase letters
    elif ch >= 'A' and ch <= 'Z':
        upper += 1
        in_word = True

    # Count lowercase letters
    elif ch >= 'a' and ch <= 'z':
        lower += 1
        in_word = True

    # Check for space to count words
    if ch == ' ':
        if in_word:
            words += 1
            in_word = False

# Count last word if sentence doesn't end with space
if in_word:
    words += 1

print("Number of words:", words)
print("Number of digits:", digits)
print("Number of uppercase letters:", upper)
print("Number of lowercase letters:", lower)
