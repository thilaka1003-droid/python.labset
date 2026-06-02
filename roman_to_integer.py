roman=input("Enter roman number")
roman_dict={
    "I":1,
    "V":5,
    "X":10,
    "L":50,
    "C":100,
    "D":500,
    "M":200
}
total=0
prev_value=0
for ch in roman[::-1]:
    value=roman_dict[ch]

    if value<prev_value:
        total-=value
    else:
        total+=value

    value=prev_value
print("Integer value",total)

