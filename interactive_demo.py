import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200

is_logged_in = True
is_true = False


x = 10//2 #5
y = 10/2 #5.0
first_name = "Dhruva"
last_name = "Vutukury"

age45 = f"hi my name is {first_name}"
print(age45)


full_name = first_name + " " + last_name
my_long_string = """hi
this is me
hello full_name"""

stars = "*" * 5
print(stars) #*****
message = "hello"
print(len(message))

age_2 = 18
message_2 = "I am " + str(age_2) + " years old"
message_3 = f"I am {age_2} years old"
print(message_2, ",", message_3)

print(full_name, my_long_string)





result_2 = 2 ** 8
result = 10 / 3 # 3.33333
result = 10 // 3 #rounds to 3

print(result, result_2)

name = "Python Learner"
print(f"Hello, {name}!")
age = 10


subtotal = 5

total_1 = subtotal * 1.0625

#good comment: using 1.0625 because sales tax in CA is 6.25%


"""
this is a multi line quote
"""
#hey what is happening
#data
numbers = [1, 2, 3, 4, 5, 6]
print(f"Numbers: {numbers}")

#calculate something
total = sum(numbers)
print(f"Total: {total}")

# First, create a variable
message = "Hello"

# Later, use it (even in a different cell)
print(message + " World!")

# Modify it
message = message.upper()
print(message)

if age > 5:
    print("hi")


    