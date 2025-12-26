string=str(input("Please enter your string: "))

string2=("")

for a in string:
    string2= a+string2

print("\n The Original String is: ", string)
print("\n The Reversed String is: ", string2)