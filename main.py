sdsdsdsimport requests
import json

API_KEY = '2e0ef07da35eb4bb1ced0d7d6598b3b8348c8ac5fe7c7446ce8ccb7c319e4a10' # Replace with your actual API key

url = "https://my.lyfta.app/api/v1/workouts"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

params = {
    "limit": 1,
    "page": 1
}

response = requests.get(url, headers=headers, params=params)
response.raise_for_status()

data = response.json()

last_workout = data["workouts"][0]

print(json.dumps(last_workout, indent=2, ensure_ascii=False))
