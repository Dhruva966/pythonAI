import requests

latitude = 48.85
longitude = 2.85



url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

response = requests.get(url)
data = response.json()

print(data)

temperature = data['current_units']['temperature_2m']
print (f"temperature in paris: {temperature} C")