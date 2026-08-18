# Exercise 1: Add Two Numbers
def add_two_numbers(a, b):
    return a + b
print(add_two_numbers(3, 5))
print(add_two_numbers(6, 7))



# Exercise 2: Print a Greeting
def greet(name):
    print(f"Hello, {name}!")
greet("Alice")


# Exercise 3: Check if Number is Even or Odd
def check_even_odd(number):
    if number % 2 == 0:
        print("Even")  
    else:
        print("Odd")
check_even_odd(7)


# Exercise 4: Sum of Numbers in a List
def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num    
        return total
    print(sum_list([1,2,3,4]))
    
    
def sum_list(numbers):
    total= 0
    for num in numbers:
        total += num
        return total
    print(sum_list([5,5,5]))
    
        
    

# Exercise 5: Print Days of the Week
def print_days():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday","Sunday"]
    for day in days:
        print(day)


# Exercise 6: Check if Number is Positive, Negative, or Zero
def check_sign(number):
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")


# Exercise 7: Repeat a Word
def repeat_word(word, times):
    return word * times
print(repeat_word("gooodbye", 3))
   





