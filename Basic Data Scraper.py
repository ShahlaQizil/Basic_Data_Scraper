import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Target URL
url = 'http://books.toscrape.com'

# 2. Headers to prevent being blocked [cite: 100, 116, 117]
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

try:
    # 3. Send HTTP request and validate [cite: 106, 122, 123]
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    # 4. Parse HTML [cite: 31, 32, 124, 125]
    soup = BeautifulSoup(response.content, 'html.parser')

    # 5. Safety check for the title [cite: 103, 127]
    if soup.title:
        print("Title: " + soup.title.text)

    # 6. Extract data using book containers (since there is no <table>)
    books = soup.find_all('article', class_='product_pod')
    
    scraped_data = [] # List to hold our rows [cite: 42, 74]

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        # Clean the price string (optional but good practice)
        scraped_data.append([title, price])

    # 7. Convert to DataFrame [cite: 48, 80]
    df = pd.DataFrame(scraped_data, columns=['Book Title', 'Price'])
    
    # 8. Display and Save [cite: 50, 54, 82, 84]
    print(df.head())
    df.to_csv('scraped_books.csv', index=False)

except requests.exceptions.RequestException as e:
    print(f"Connection Error: {e}") [cite: 110, 131, 132]
