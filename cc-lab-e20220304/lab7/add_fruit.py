import json
import requests

url = 'https://x3evl9pu91.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

print("POST Payload:")
print(json.dumps(new_fruit, indent=4))

final_url = f'{url}/fruit'

response = requests.post(final_url, json=new_fruit)

print("POST Status:", response.status_code)
print("POST Response:")
print(response.text)

final_url = f'{url}/fruit/Grapes'

response = requests.get(
    final_url,
    params={'color': 'Green'}
)

print("\nGET Status:", response.status_code)
print("GET Response:")
print(json.dumps(response.json(), indent=4))