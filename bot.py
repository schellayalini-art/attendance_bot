from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests

# ====== YOUR DETAILS ======
IMS_URL = "https://ims.ritchennai.edu.in/login"
USERNAME = "2117250070056"
PASSWORD = "8438028607"

BOT_TOKEN = "8745910197:AAHgVXsbWVnxM_ikJ56gMGU-wasdCbo0We4"
CHAT_ID = "8030456730"

# ====== BROWSER SETUP ======
options = webdriver.ChromeOptions()
options.add_argument("--headless")

driver = webdriver.Chrome(options=options)

# ====== LOGIN ======
driver.get(IMS_URL)
time.sleep(3)

# Update selectors based on your portal
driver.find_element(By.ID, "username").send_keys(USERNAME)
driver.find_element(By.ID, "password").send_keys(PASSWORD)
driver.find_element(By.ID, "login").click()

time.sleep(5)

# ====== NAVIGATE TO ATTENDANCE ======
driver.get("ATTENDANCE_PAGE_LINK")
time.sleep(5)

# ====== SCREENSHOT ======
driver.save_screenshot("attendance.png")

driver.quit()

# ====== SEND TO TELEGRAM ======
url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

with open("attendance.png", "rb") as photo:
    requests.post(url, data={"chat_id": CHAT_ID}, files={"photo": photo})
