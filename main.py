from bs4 import BeautifulSoup
import requests

url = "https://www.workatastartup.com/companies/fetch"
response = requests.get(url)
content = response.json()
print(content)
# soup = BeautifulSoup(content.text, "lxml")
# job = soup.find_all('div', class_='bg-beige-lighter  mb-5 rounded pb-0')

# print(job)

  