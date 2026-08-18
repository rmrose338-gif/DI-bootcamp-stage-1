#1 Given a list [1, 2, 3, 4,],print out all the values in the list in the list one by one.
import string


my_list = [1, 2, 3, 4]
for value in my_list:
    print(value)
#2 Given a list [1, 2, 3, 4], print out all the values in the list multiplied by 20
my_list = [1, 2, 3, 4]
for value in my_list:
    print(value * 20)
#3 Given a list ["Elie", "Tim", "Matt"], return a new list with only the first letter of each name: ["E", "T", "M"].

names = ["Elie", "Tim", "Matt"]
first_letters = [name[0] for name in names]
print(first_letters)  # Output: ['E', 'T', 'M']
#4 Given a list [1, 2, 3, 4, 5, 6], return a new list with all the even values: [2, 4, 6]
even_values = [value for value in [1, 2, 3, 4, 5, 6] if value % 2 == 0]
print(even_values)  # Output: [2, 4, 6]
#5 Given two lists [1, 2, 3, 4] and [3, 4, 5, 6], return a new list that contains only the values present in both lists: [3, 4].
common_values = [value for value in [1, 2, 3, 4] if value in [3, 4, 5, 6]]
print(common_values)  # Output: [3, 4]
#6 Given a list of words ["Elie", "Tim", "Matt"], return a new list with each word reversed and in lowercase: ["eile", "mit", "ttam"]
words = ["Elie", "Tim", "Matt"]
reversed_lowercase = [word[::-1].lower() for word in words]
print(reversed_lowercase)  # Output: ['eile', 'mit', 'ttam']

#7 Given two strings "first" and "third", return a new list of the letters that are present in both strings: ["i", "r", "t"].
letters = [char for char in "first" if char in "third"]
print(letters)  # Output: ['i', 'r', 't']

#8 For all numbers between 1 and 100, return a list of the numbers that are divisible by 12: [12, 24, 36, 48, 60, 72, 84, 96].
divisible_by_12 = [num for num in range(1, 101) if num % 12 == 0]
print(divisible_by_12)  # Output: [12, 24, 36, 48, 60, 72, 84, 96]
#9 Given the string "amazing", return a list with all the vowels removed: ["m", "z", "n", "g"].
vowels = "aeiou"
consonants = [char for char in "amazing" if char not in vowels]
print(consonants)  # Output: ['m', 'z', 'n', 'g']

#10 Generate a list with the following value: [[0, 1, 2], [0, 1, 2], [0, 1, 2]].
generated_list = [[0, 1, 2] for _ in range(3)]
print(generated_list)  # Output: [[0, 1, 2], [0, 1, 2], [0, 1, 2]]

#11 Generate a list with the following structure:

[
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
]

