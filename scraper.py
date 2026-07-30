import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def get_rating(class_list):
    """Convert string rating from class to integer."""
    ratings = {
        'One': 1,
        'Two': 2,
        'Three': 3,
        'Four': 4,
        'Five': 5
    }
    for class_name in class_list:
        if class_name in ratings:
            return ratings[class_name]
    return 0

def scrape_books():
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    books_data = []
    page = 1
    
    print("Starting scraping process...")
    
    while True:
        print(f"Scraping page {page}...")
        url = base_url.format(page)
        
        # Books to scrape first page is just index.html, but page-1.html works too, actually it might be page-1.html.
        # Wait, the first page is usually http://books.toscrape.com/catalogue/page-1.html
        # Let's check. Actually, http://books.toscrape.com/catalogue/page-1.html works perfectly.
        
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"Failed to retrieve page {page} or reached the end. Status code: {response.status_code}")
            break
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Check if we hit a 404 page that returns 200 (sometimes websites do this, though books.toscrape returns 404)
        books = soup.find_all('article', class_='product_pod')
        
        if not books:
            print("No books found on this page. Stopping.")
            break
            
        for book in books:
            # Title
            title_tag = book.find('h3').find('a')
            title = title_tag['title'] if title_tag and 'title' in title_tag.attrs else title_tag.text
            
            # Price
            price_tag = book.find('p', class_='price_color')
            price = price_tag.text if price_tag else "N/A"
            
            # Rating
            rating_tag = book.find('p', class_='star-rating')
            rating = get_rating(rating_tag['class']) if rating_tag else 0
            
            # Availability
            availability_tag = book.find('p', class_='instock availability')
            availability = availability_tag.text.strip() if availability_tag else "Unknown"
            
            books_data.append({
                'Title': title,
                'Price': price,
                'Rating (out of 5)': rating,
                'Availability': availability
            })
            
        # Optional: be nice to the server and wait a bit
        time.sleep(1)
        
        # Check if there is a 'next' button
        next_button = soup.find('li', class_='next')
        if not next_button:
            print("No more pages found.")
            break
            
        page += 1

    print(f"\nScraping complete! Total books scraped: {len(books_data)}")
    
    # Save to CSV
    df = pd.DataFrame(books_data)
    csv_filename = "books.csv"
    df.to_csv(csv_filename, index=False, encoding='utf-8')
    print(f"Data saved successfully to {csv_filename}")

if __name__ == "__main__":
    scrape_books()
