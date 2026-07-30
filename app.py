# pyrefly: ignore [missing-import]
from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load books from our scraped CSV data
try:
    df = pd.read_csv('books.csv')
    
    all_books = []
    images = ["static/images/scifi.png", "static/images/fantasy.png", "static/images/mystery.png"]
    
    for index, row in df.head(30).iterrows():
        book = {
            "id": index,
            "title": row['Title'],
            "author": "Unknown Author",
            "price": row['Price'],
            "rating": int(row['Rating (out of 5)']),
            "availability": row['Availability'],
            "image": images[index % len(images)],
            "tag": "Fiction"
        }
        all_books.append(book)
        
    BOOKS = all_books[:12]
    BEST_SELLERS = all_books[12:24]
except Exception as e:
    print(f"Could not load books.csv: {e}")
    BOOKS = []
    BEST_SELLERS = []

@app.route('/')
def index():
    return render_template('index.html', books=BOOKS)

@app.route('/bestsellers')
def bestsellers():
    return render_template('bestsellers.html', books=BEST_SELLERS)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
