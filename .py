print("Welcome to the Positive/Negative identifier")
inp = int(input("Enter the number that you want to identify"))

# The proccessing part!
if inp > 0:
    print(inp, " is a Positive Number.")
elif inp < 0:
    print(inp, " is a Negative Number.")
else:
    print(inp, " is just ", inp)
