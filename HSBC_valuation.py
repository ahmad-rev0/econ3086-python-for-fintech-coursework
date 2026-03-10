import requests
import json
import time
import random


# Complete the following function to get HSBC property valuation
# Use it to find the valuation of
# - Flat A(DV=A), Block/Tower 1(DV=nil,9496,nil),Sorrento(DV=2373),Tsimshatsui(DV=29),Kowloon(DV=2) of 8 - 15/F(DV=15)

def get_hsbc_valuation(zoneId, districtId, estateId, blockId, floor, flat):

    url = f"https://rbwm-api.hsbc.com.hk/digital-pws-tools-mortgages-eapi-prod-proxy/v1/mortgages/property-valuation"

    headers = {
    'Accept': '*/*',
    'Accept-Language': 'en-US,en;q=0.9',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://www.hsbc.com.hk',
    'Referer': 'https://www.hsbc.com.hk/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
    'client_id': '5eca677638ab454086052a18da4e2cb0',
    'client_secret': 'd35073Cf96B64b1E9CE25f4E07746300',
    'sec-ch-ua': '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
    'locale': 'en_HK',
    'zoneId': '{}'.format(zoneId),
    'districtId': '{}'.format(districtId),
    'estateId': '{}'.format(estateId),
    'blockId': '{}'.format(blockId),
    'floor': '{}'.format(floor),
    'flat': '{}'.format(flat),
    }

    response = requests.post(
    'https://rbwm-api.hsbc.com.hk/digital-pws-tools-mortgages-eapi-prod-proxy/v1/mortgages/property-valuation',
    headers=headers,
    json=json_data,
    )

    jsonFormat = response.json()
    return jsonFormat["valn"]

print(get_hsbc_valuation("2", "29", "2373", "nil,9496,nil", "15", "A"))

