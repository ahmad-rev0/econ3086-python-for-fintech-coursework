import requests
currency = input("Enter the currency you wish to see the price of gold in: ") 
url = "https://live-metal-prices.p.rapidapi.com/v1/latest/XAU/{}".format(currency)

headers = {
	"x-rapidapi-key": "e136336e6emsh0c5ee1c837b4ec4p1e3bc5jsn2493dc302745",
	"x-rapidapi-host": "live-metal-prices.p.rapidapi.com"
}

response = requests.get(url, headers=headers)
data = response.json()
output = data["rates"]["XAU"]
print(output)