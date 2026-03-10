import requests
import bs4
import time
import random

# https://www.28hse.com/en/

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Firefox/60.0.2',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_13_5) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/11.1.1 Safari/605.1.15'
]



def get_random_user_agent():
    return random.choice(USER_AGENTS)


def get_property_name(id):
    url = f"https://www.28hse.com/en/rent/office/property-{id}"
    headers = {
        'User-Agent': get_random_user_agent()
    }

    response = requests.get(url, headers=headers)
    text = response.text
    html = bs4.BeautifulSoup(text, 'html.parser')
    description = html.find("div", class_="ui container content_body").find("div", class_="ui large message").find("div", class_="header").text.strip()
    rental = html.find("td", string="Monthly Rental").parent.find("div").text.strip()
    return rental, description

print(get_property_name(3207699))
