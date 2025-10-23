# to convert py to exe, use the command:
# pip install pyinstaller
# pyinstaller --onefile NewsHeadlines.py


from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import pandas as pd
from datetime import datetime
import os
import sys

application_path = os.path.dirname(sys.executable)  # where exe will be saved
datetime_now = datetime.now().strftime("%Y_%m_%d %H%M%S") 

website = "https://www.hindustantimes.com/"
path = "C:/WebDriver/msedgedriver.exe"

options = Options()
options.add_experimental_option("detach", True)    # keeps Edge open after script execution
options.add_argument("--log-level=3") # suppresses logs
options.add_experimental_option("excludeSwitches", ["enable-logging"]) # suppresses logs
# options.add_argument("--headless=new")  # Use the new headless mode
options.add_argument("--disable-gpu")   # Recommended for Windows, improves perfomance

driver = webdriver.Edge(service=Service(path), options=options)
driver.get(website)

headlines = driver.find_elements(by="xpath", value='//h2[@class="hdg3"]')

titles = []
links = []

for headline in headlines:
  title = headline.find_element(by="xpath", value=f'./a').text
  link = headline.find_element(by="xpath", value=f'./a').get_attribute('href')

  titles.append(title)
  links.append(link)  

newsDictionary = {
    "Title": titles,
    "Link": links
}

df_headlines = pd.DataFrame(newsDictionary)
file_name = f"Headline_{datetime_now}.csv"
final_path = os.path.join(application_path, file_name)
df_headlines.to_csv(final_path)

driver.quit()  # Close the browser after execution