# This program creates a simple student profile using variables and prints it nicely

# Storing personal information in variables
first_name = "Robin"
last_name = "Rio"
age = 19
city = "Santa Monica"
previous_career = "Content Creator / Dancer"
why_code = "to work in tech while working on my games."
fun_fact = "I’m building a horror game with different universes."

# Creating a separator line using string multiplication
line = "=" * 44

# Printing the formatted profile using f-strings
print(line)
print("         Student Profile")
print(line)

# Combining first and last name into one line
print(f"Name:       {first_name} {last_name}")
print(f"Age:        {age}")
print(f"City:       {city}")
print(f"Previous Career: {previous_career}")

print("\nWhy I'm learning to code:")
print(f"\"{why_code}\"")

print(f"\nFun fact: {fun_fact}")
print(line)