import datetime as dt

colors = ["red", "green", "blue"]


# Web requests
#import requests

#response = requests.get("https://api.example.com/data")
#data = response.json()

# Data analysis
import pandas as pd

# Create a simple DataFrame
data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['NYC', 'LA', 'Chicago']
}
df = pd.DataFrame(data)
print(df)

def greet(mango):
    print("hi")
#   global colors.append(mango)
  #  pass


greet("mango")
for color in colors:
    print(f"I like {color}")
