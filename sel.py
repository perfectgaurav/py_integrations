from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com/")

# Find the search box by name
search_box = driver.find_element(By.XPATH, "//textarea[@id='APjFqb']")

# Send keys to the search box
search_box.send_keys("Gaming mouse")

# Press Enter to search
search_box.send_keys(Keys.ENTER)
WebDriverWait(driver, 100).until(EC.presence_of_element_located((By.XPATH, "//body/div[@id='searchform']/div[2]/form[1]/div[1]/div[1]/div[2]/a[1]/img[1]")))

# Wait until the search results are loaded
# try:
#     # Wait up to 10 seconds until an element with the ID "rcnt" is located
#     WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.XPATH, "//body/div[@id='searchform']/div[2]/form[1]/div[1]/div[1]/div[2]/a[1]/img[1]"))
#     )
# finally:
#     # Once the results are loaded, find the link to YouTube and click it
#     youtube_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Buy Gaming Mice Online at Low Prices in India")
#     youtube_link.click()
#
#     # Wait until the YouTube page is loaded
#     WebDriverWait(driver, 100).until(
#         EC.title_contains("Gaming mouse - Google Search")
#     )

# Close the browser
# driver.quit()
