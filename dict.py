#1 Given a list: [("name", "Elie"), ("job", "Instructor")], create a dictionary that looks like this: {'job': 'Instructor', 'name': 'Elie'}
data = [("name", "Elie"), ("job", "Instructor")]
my_dict = dict(data)
print(my_dict)  # Output: {'name': 'Elie', 'job': 'Instructor'}

#2 Given two lists: ["CA", "NJ", "RI"] and ["California", "New Jersey", "Rhode Island"], return a dictionary that looks like this: {'CA': 'California', 'NJ': 'New Jersey', 'RI': 'Rhode Island'}.
states = ["CA", "NJ", "RI"]
names = ["California", "New Jersey", "Rhode Island"]
my_dict = dict(zip(states, names))
print(my_dict)  # Output: {'CA': 'California', 'NJ': 'New Jersey', 'RI': 'Rhode Island'}

#3 Create a dictionary where the keys are vowels in the alphabet and the values are 0. Your dictionary should look like this: {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}. (Do not use the fromkeys method).
vowels = ['a', 'e', 'i', 'o', 'u']
my_dict = {vowel: 0 for vowel in vowels}
print(my_dict)  # Output: {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

#4 Create a dictionary where the key is the position of the letter in the alphabet, and the value is the letter itself.
alphabet_dict = {i: chr(64 + i) for i in range(1, 27)}
print(alphabet_dict)  # Output: {1: 'A', 2: 'B', 3: 'C', 4: 'D', 5: 'E', 6: 'F', 7: 'G', 8: 'H', 9: 'I', 10: 'J', 11: 'K', 12: 'L', 13: 'M', 14: 'N', 15: 'O', 16: 'P', 17: 'Q', 18: 'R', 19: 'S', 20: 'T', 21: 'U', 22: 'V', 23: 'W', 24: 'X', 25: 'Y', 26: 'Z'}