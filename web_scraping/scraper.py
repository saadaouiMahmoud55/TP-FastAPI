import requests
from bs4 import BeautifulSoup
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://example.com"

response = requests.get(url, timeout=15, verify=False)
soup = BeautifulSoup(response.text, "html.parser")

titles = soup.find_all("h2")

for t in titles:
    print(t.text)
