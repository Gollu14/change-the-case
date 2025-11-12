# python program to change the cases of letters
# in a string
def changeTheCase(s):
    result = " "
    for i in s:
        # changing lower case to upper case
        if i.islower():
            result = result + i.upper()
        # upper case to lower case
        if i.isupper():
            result = result + i.lower()
    return result


#driver code
inp = input("Enter string: ")
print("String after changing lower case to upper vice verse: ")
print(changeTheCase(inp))