import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import time
import random

# Define search parameters
keywords = ["nike", "puma", "adidas", "running shoes", "athletic shoes", "basketball shoes", "football shoes",
            "sneakers", "innovation", "digital transformation", "eco-friendly", "Circular Design", "recycle",
            "AI shopping", "athletic shoes", "sustainability"]

base_url = "https://news.search.yahoo.com/search"
start_date = datetime(2003, 1, 1)
end_date = datetime(2023, 12, 31)
date_format = "%Y-%m-%d"  # Yahoo often uses YYYY-MM-DD format in query parameters
output_file = '../data/yahoo_news_scraped_data.csv'

# Create the CSV file and write headers if it doesn't exist
'''with open(output_file, 'w', encoding='utf-8') as f:
    f.write('keyword,title,link,summary,date\n')'''

# Iterate through the keywords
for keyword in keywords:
    current_date = start_date
    while current_date <= end_date:
        # Set up query parameters
        formatted_start_date = current_date.strftime(date_format)
        formatted_end_date = (current_date + timedelta(days=30)).strftime(date_format)
        params = {
            'p': keyword,
            'fr2': 'news',
            'btf': 'c',
            'sfrom': formatted_start_date,
            'sto': formatted_end_date
        }

        # Request Yahoo News search
        try:
            print(f"Scraping articles for keyword '{keyword}' from {formatted_start_date} to {formatted_end_date}...")
            response = requests.get(base_url, params=params)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            # Parse news articles
            articles = soup.find_all('div', class_='NewsArticle')
            for article in articles:
                title = article.find('h4').text if article.find('h4') else "N/A"
                link = article.find('a', href=True)['href'] if article.find('a', href=True) else "N/A"
                summary = article.find('p').text if article.find('p') else "N/A"
                date = article.find('time').text if article.find('time') else formatted_start_date

                # Append data to the CSV file
                with open(output_file, 'a', encoding='utf-8') as f:
                    f.write(f'"{keyword}","{title}","{link}","{summary}","{date}"\n')

            print(f"Scraped {len(articles)} articles for keyword '{keyword}' from {formatted_start_date} to {formatted_end_date}")

        except Exception as e:
            print(f"Error scraping for keyword '{keyword}' from {formatted_start_date} to {formatted_end_date}: {e}")

        # Increment date range by 30 days
        current_date += timedelta(days=30)

        # Add a random delay between requests to avoid blocking
        wait_time = random.randint(5, 15)
        print(f"Waiting for {wait_time} seconds to avoid blocking...")
        time.sleep(wait_time)

print("Scraping completed.")
