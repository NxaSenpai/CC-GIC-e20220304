import json
import requests

url = 'https://x3evl9pu91.execute-api.us-east-1.amazonaws.com/v1'

fruit = 'Apple'
color = 'Red'

final_url = f'{url}/fruit/{fruit}'

response = requests.get(
    final_url,
    params={'color': color}
)

print("HTTP Status:", response.status_code)
print(json.dumps(response.json(), indent=4))