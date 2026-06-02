# Python program to perform file operations 

# Accept source file name from user
source_file = input("Enter the source file name: ")

# 1. Display the first N lines of the file
n = int(input("Enter the number of lines to display: "))

file = open(source_file, "r")
lines = file.readlines()
print("\n--- First", n, "Lines of the File ---")
for line in lines[:n]:
    print(line, end="")

file.close()

# 2. Copy contents of one file to another file
destination_file = input("\nEnter the destination file name: ")

src = open(source_file, "r")
content = src.read()

dest = open(destination_file, "w")
dest.write(content)

src.close()
dest.close()

print("\nFile copied successfully.")

# 3. Display contents of copied file in reversed order
file = open(destination_file, "r")
copied_lines = file.readlines()

print("\n--- Contents of Copied File in Reversed Order ---")
for line in reversed(copied_lines):
    print(line, end="")

file.close()
