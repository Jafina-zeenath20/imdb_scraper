from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Optional: Run in headless mode
headless_mode = False
options = Options()
if headless_mode:
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")

# Start WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

url = "https://www.imdb.com/chart/top/"
driver.get(url)

# Wait until the movie list loads
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.ipc-metadata-list li")))

# Find all movie list items
movies = driver.find_elements(By.CSS_SELECTOR, "ul.ipc-metadata-list li")

movie_titles, movie_years, movie_ratings, movie_ranks = [], [], [], []

print(f"Found {len(movies)} movies, extracting details...")

for rank, movie in enumerate(movies, start=1):
    # Title
    title = movie.find_element(By.CSS_SELECTOR, "h3").text.strip()
    
    # Year (Find text in parentheses)
    try:
        year = movie.find_element(By.XPATH, ".//span[contains(text(), '(')]").text.strip("()")
    except:
        year = "N/A"
    
    # Rating
    try:
        rating = movie.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text.strip()
    except:
        rating = "N/A"
    
    movie_titles.append(title)
    movie_years.append(year)
    movie_ratings.append(rating)
    movie_ranks.append(rank)

# Save to CSV
df = pd.DataFrame({
    "Rank": movie_ranks,
    "Title": movie_titles,
    "Year": movie_years,
    "IMDb Rating": movie_ratings
})
df.to_csv("imdb_top_250.csv", index=False)

print(f"Scraping complete! Data saved to imdb_top_250.csv with {len(df)} movies.")

driver.quit()
