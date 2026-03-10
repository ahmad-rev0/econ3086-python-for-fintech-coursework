# Instructions. Implement the following functions with the help of API in RapidAPI.com
#
# Hints: use this API https://rapidapi.com/exchangerateapi/api/exchangerate-api

# Return the amount with real time rate

import requests



def get_exchange_rate(amount, from_currency, to_currency):
    url = "https://exchangerate-api.p.rapidapi.com/rapid/latest/{}".format(from_currency)

    headers = {
	"x-rapidapi-key": "e136336e6emsh0c5ee1c837b4ec4p1e3bc5jsn2493dc302745",
	"x-rapidapi-host": "exchangerate-api.p.rapidapi.com"
}

    response = requests.get(url, headers=headers)
    JSONresponse = response.json()
    JSONout = JSONresponse['rates'][to_currency]
    return JSONout*amount


print(get_exchange_rate(10000,"HKD","USD"))  # should give roughly 1278
print(get_exchange_rate(1000000,"JPY","HKD"))  # should give roughly 52000