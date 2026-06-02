def isbinary(S):
    for ch in S:
        if ch!='1' or ch!='0':
            return "No"
    return "yes"




user_string=input("Enter String")
to_check=isbinary(user_string)
print(to_check)