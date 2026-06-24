from time import sleep
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

URL_ZILLOW = "https://appbrewery.github.io/Zillow-Clone/"
URL_FORMS = "https://docs.google.com/forms/d/e/1FAIpQLScPmKbJKlVfLb6RdDmKOdkPJNuqu63HSuI8P8jWbqXL_ogMsw/viewform"

response = requests.get(URL_ZILLOW)
soup = BeautifulSoup(response.text, "html.parser")

all_links = [
    href if href.startswith("http")
    else f"https://www.zillow.com{href}"
    for link in soup.select(".StyledPropertyCardDataWrapper a")
    if (href := link.get("href"))
]

all_prices = [
    "'" + price.get_text().split("/")[0].split("+")[0]
    for price in soup.select(".PropertyCardWrapper span")
    if "$" in price.get_text()
]

all_addresses = [
    " ".join(
        address.get_text()
        .replace("|", "")
        .split()
    )
    for address in soup.select("address")
]

print(f"Imóveis encontrados: {len(all_links)}")

options = Options()

driver = webdriver.Chrome(options=options)

for i, (address, price, link) in enumerate(
        zip(all_addresses, all_prices, all_links), start=1):

    print(f"[{i}/{len(all_links)}] Enviando...")

    driver.get(URL_FORMS)

    sleep(2)

    campos = driver.find_elements(
        By.CSS_SELECTOR,
        'input[type="text"]'
    )

    campos[0].send_keys(address)
    campos[1].send_keys(price)
    campos[2].send_keys(link)

    driver.find_element(
        By.XPATH,
        '//span[text()="Enviar"]'
    ).click()

    print(f"[{i}/{len(all_links)}] Enviado com sucesso!")

    sleep(2)

print("Todas as respostas foram enviadas!")

driver.quit()