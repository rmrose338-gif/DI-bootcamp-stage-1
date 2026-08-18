#1Declare a variable called first and assign it to the value "Hello World".
first = "Hello, World!"
print(first)

#2Write a comment that says "This is a comment."
# This is a comment

#3 Log a message to the terminal that says "I AM A COMPUTER!"
print("I AM A COMPUTER!")

#4 Write an if statement that checks if 1 is less than 2 and if 4 is greater than 2. If it is, show the message "Math is fun."
if 1 < 2 and 4 > 2:
    print("Math is fun.")

#5 Assign a variable called nope to an absence of value.
nope = None
print(nope == None) #True

#6 Use the language’s “and” boolean operator to combine the language’s “true” value with its “false” value.
true_value = True
false_value = False
result = true_value and false_value
print(result)  # False

#7 Calculate the length of the string "What's my length?" and store it in a variable.
length = len("What's my length?") 

#8 Convert the string "i am shouting" to uppercase.
print("i am shouting".upper())

#9 Convert the string "1000"to the number 1000.
number= int("1000 ")

#10 Combine the number 4 with the string "real" to produce "4real".
print(4 == float(4))

#11 Combine the number 4 with the string "real" to produce "4real". 
print(str(4) + "real")

#12 Record the output of the expression 1 / 0.
# This will raise a ZeroDivisionError
# print(1 / 0)

#13 Determine the type of [].
print(type([]))

#14 Ask the user for their name, and store it in a variable called name.
name = input("What is your name? ")
print(f"Hello, {name}!")

#15 Ask the user for a number. If the number is negative, show a message that says "That number is less than 0!" If the number is positive, show a message that says "That number is greater than 0!" Otherwise, show a message that says "You picked 0!."
number = float(input("Please enter a number: "))

#16 Find the index of "l" in "apple".
index = "apple".index("l")
print(index)

#17 Check whether "y" is in "xylophone".
is_in = "y" in "xylophone"
print(is_in)

#18 Check whether a string called my_string is all in lowercase.
my_string = "hello"
is_lower = my_string.islower()
print(is_lower)