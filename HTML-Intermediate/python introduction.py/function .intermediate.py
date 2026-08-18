#exercise1
def find_largest(numbers):
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest

print(find_largest([1, 2, 3 ,4]))   #Output:4branch 'main' set up to track 'origin/main'
print(find_largest([10, 20, 5]))    #output:20


#exercise2
def check_lettter(word,letter):
    return letter in word 
print(check_lettter("apple", "a"))  #Output: True
print(check_lettter("banana" , "z"))#Output: False

#exercise3
def count_to_number(number):
    for i in range(1, number + 1):
        print(i)