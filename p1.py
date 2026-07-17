#Accepts user input for name age
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# 1. Using string concatenation
print("Using concatenation: My name is " + name + " and I am " + str(age) + " years old.")

# 2. Using format() method
print("Using format(): My name is {} and I am {} years old.".format(name, age))

# 3. Using f-strings
print(f"Using f-string: My name is {name} and I am {age} years old.")
                      