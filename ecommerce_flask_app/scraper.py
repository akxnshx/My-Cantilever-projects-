import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Website URL
url = 'https://books.toscrape.com/catalogue/page-1.html'
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Scrape book data
books = soup.find_all('article', class_='product_pod')

data = []
for book in books:
    title = book.h3.a['title']
    price = book.find('p', class_='price_color').text.strip()
    rating = book.p['class'][1]  # Star rating
    data.append({'Title': title, 'Price': price, 'Rating': rating})

# Save to Excel
df = pd.DataFrame(data)
excel_path = os.path.abspath("books.xlsx")
df.to_excel(excel_path, index=False)

print("Data Saved Successfully to books.xlsx")
print("📂 Current directory:", os.getcwd())
print("📁 Saved to:", excel_path)

# Now safely "try to read"
print("Trying to read:", excel_path)
df_read = pd.read_excel(excel_path)
print(df_read.head())  # Just to confirm reading works
