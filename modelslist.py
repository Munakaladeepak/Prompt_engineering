import requests

API_KEY = "AIzaSyAqxicX567ZlzgH8dzvonK5RET8ZM_N1Ik"
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"

response = requests.get(url)
if response.status_code == 200:
    models = response.json().get("models", [])
    for model in models:
        print(model["name"])
else:
    print(f"Error: {response.status_code}, {response.text}")
    