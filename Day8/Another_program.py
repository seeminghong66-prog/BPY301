import requests

r = requests.get("https://127.0.0.1:5000/api/summary")

data = r.json()
print(len(data), "states")
print(data[0])
print(data[0]["left_over"])