import requests
import json

username = input("Please enter a username:")

try:
    response = requests.get("https://api.github.com/users/"+str(username)+"/events")
    response.raise_for_status()
    response.json()
    pretty_json = json.dumps(response.json(), indent=4)
    print(pretty_json)
except requests.exceptions.HTTPError as e:
    print("This username does not exist, please enter another username")
