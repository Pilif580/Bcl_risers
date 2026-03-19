import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- CONFIG ---
URL = "https://hackastat.eu/en/players-stats/?league%5B%5D=4&season%5B%5D=2025-2026&phase%5B%5D=ROUND+OF+16&team%5B%5D=1&team%5B%5D=2&team%5B%5D=8&team%5B%5D=27&team%5B%5D=75&team%5B%5D=89&team%5B%5D=34&team%5B%5D=82&outcome=&location=&from=&to=&min_gp=5&min_min=50&min_stat1=&min_stat_val1=&min_stat2=&min_stat_val2=&min_stat3=&min_stat_val3=&per_mode=per_game&limit=100#player-stats"  # Change to the table page you want
OUTPUT_FILE = "hackastat_data.csv"
# --------------

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
driver.get(URL)

# Wait for the table to load
wait = WebDriverWait(driver, 15)
wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))
time.sleep(3)  # Extra wait for JS to finish rendering

# Extract headers
table = driver.find_element(By.TAG_NAME, "table")
headers = [th.text.strip() for th in table.find_elements(By.TAG_NAME, "th")]

# Extract rows
rows = []
for tr in table.find_elements(By.CSS_SELECTOR, "tbody tr"):
    cells = [td.text.strip() for td in tr.find_elements(By.TAG_NAME, "td")]
    if cells:
        rows.append(cells)

driver.quit()

df = pd.DataFrame(rows, columns=headers if headers else None)
df.to_csv(OUTPUT_FILE, index=False)
print(f"Saved {len(df)} rows to {OUTPUT_FILE}")
