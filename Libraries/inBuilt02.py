import requests
response =requests.get("https://api.github.com")
print(f"Status Code: {response.status_code},\n headers: {response.headers['Content-Type']},\n{response.json()['current_user_url']}")  