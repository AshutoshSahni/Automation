# extract tables from a webpage using pandas and BeautifulSoup

import pandas as pd
import requests
from bs4 import BeautifulSoup
from io import StringIO

# Set up headers to mimic a web browser
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# Make request to the webpage
url = 'https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes'
response = requests.get(url, headers=headers)
simpsons = pd.read_html(StringIO(response.text))

print(len(simpsons))  # get the number of tables
print(simpsons[0])    # Display the first table