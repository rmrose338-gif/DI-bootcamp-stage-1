new_str = "hello "
for c in 'world':
    new_str += c
    #1st iteration: new_str = "hello w"
    #2nd iteration: new_str = "hello wo"
    #3rd iteration: new_str = "hello wor"
    #4th iteration: new_str = "hello worl"
    #5th iteration: new_str = "hello world"
print(new_str)


opnion = "this Is nIce"
opnion = opnion.capitalize()
print(opnion) # 'This is nice'/
  
  
instructor = 'chebby'
print(instructor.find('c')) # 0
print(instructor.find('b')) # it IS case sensitive so it returns -1 which means there is no such character in the string

def add_two_numbers():
    return 5 + 5

result = add_two_numbers()
print(result) # 10

def pet_names(cat_name="Mittens", dog_name="Fido"):
    print(f"My cat's name is {cat_name} and my dog's name is {dog_name}.")
    print(pet_names("Mittens", "Fido")) # My cat's name is Mittens and my dog's name is Fido
    

def introduce_pets[cat_name, dog_name]:
    return f"My cat's name is {cat_name} and my dog's name is {dog_name}."
def add(a: int = 5, b: int = 5) -> int:
    