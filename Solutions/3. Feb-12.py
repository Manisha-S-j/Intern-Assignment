
# // Smart Input Program
# // Description : Build a Python program that takes name, age, hobby 
# // and prints a personalized message while categorizing age using conditionals.

# Taking user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")
# Categorizing age
if age < 13:
    age_category = "child"
    
elif 13 <= age < 20:
    age_category = "teenager"
elif 20 <= age < 60:
    age_category = "adult"
else:
    age_category = "senior"
# Printing personalized message
print(f"Hello {name}! You are a {age_category} who enjoys {hobby}. Keep pursuing your passion!")
