import requests

name = input("Enter username: ")

url = "https://twitter241.p.rapidapi.com/user"

querystring = {"username":"{}".format(name)}

headers = {
	"x-rapidapi-key": "e136336e6emsh0c5ee1c837b4ec4p1e3bc5jsn2493dc302745",
	"x-rapidapi-host": "twitter241.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)
JSONresp = response.json()
restID = JSONresp['result']['data']['user']['result']['professional']['rest_id']

import requests

url = "https://twitter241.p.rapidapi.com/user-tweets"

querystring = {"user":"{}".format(restID),"count":"20"}

headers = {
	"x-rapidapi-key": "e136336e6emsh0c5ee1c837b4ec4p1e3bc5jsn2493dc302745",
	"x-rapidapi-host": "twitter241.p.rapidapi.com"
}

response2 = requests.get(url, headers=headers, params=querystring)
