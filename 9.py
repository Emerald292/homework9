import requests
from bs4 import BeautifulSoup

url = "https://bank.gov.ua/ua/markets/exchangerates"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

rates = soup.find_all("tr")

for rate in rates:
    text = rate.text

    if "USD" in text:
        print(text)