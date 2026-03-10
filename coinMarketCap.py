#This example uses Python 2.7 and the python-request library.

from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json

url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
parameters = {
  'start':'1',
  'limit':'5000',
  'convert':'USD'
}
headers = {
  'Accepts': 'application/json',
  'X-CMC_PRO_API_KEY': 'e1811479-2099-4287-996f-4d0cb8cf92e8',
}

session = Session()
session.headers.update(headers)
def get_coin_price():
    try:
        response = session.get(url, params=parameters)
        data = json.loads(response.text)
  
    except (ConnectionError, Timeout, TooManyRedirects) as e:
        print(e)
    return data['data'][1]['quote']['USD']['price']

print("Price of Ethereum in USD: {}".format(get_coin_price()))