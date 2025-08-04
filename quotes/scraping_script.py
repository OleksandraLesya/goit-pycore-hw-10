# D:\HWPW10\quotes\scraping_script.py

import requests
from bs4 import BeautifulSoup
import json
import re  # Import regular expression module

# Base URL of the website to scrape
BASE_URL = "http://quotes.toscrape.com"


def scrape_quotes():
    """
    Scrapes quotes, authors, and tags from quotes.toscrape.com.
    Saves authors and quotes data into separate JSON files.
    """
    authors_data = {}  # Dictionary to store author details (unique by fullname)
    quotes_data = []  # List to store quote details

    page_num = 1
    while True:
        # Construct the URL for the current page
        url = f"{BASE_URL}/page/{page_num}/"
        print(f"Scraping page: {url}")  # Print current page being scraped

        response = requests.get(url)
        # If the page does not exist, break the loop
        if response.status_code != 200:
            print(f"Failed to retrieve page {url}. Status code: {response.status_code}. Stopping.")
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        quotes_on_page = soup.find_all('div', class_='quote')

        # If no quotes are found on the page, it means we've reached the end
        if not quotes_on_page:
            print("No more quotes found. Stopping scraping.")
            break

        for quote_div in quotes_on_page:
            # Extract quote text
            text = quote_div.find('span', class_='text').get_text(strip=True)

            # Extract author name and details URL
            author_name = quote_div.find('small', class_='author').get_text(strip=True)
            author_details_url = quote_div.find('a')['href']

            # Extract tags
            tags_elements = quote_div.find('div', class_='tags').find_all('a', class_='tag')
            tags = [tag.get_text(strip=True) for tag in tags_elements]

            # Add quote to quotes_data list
            quotes_data.append({
                "quote": text,
                "author": author_name,
                "tags": tags
            })

            # Scrape author details if not already collected
            if author_name not in authors_data:
                author_full_url = f"{BASE_URL}{author_details_url}"
                author_response = requests.get(author_full_url)
                if author_response.status_code == 200:
                    author_soup = BeautifulSoup(author_response.text, 'html.parser')
                    # Extract author's birth date and location
                    born_date_element = author_soup.find('span', class_='author-born-date')
                    born_date = born_date_element.get_text(strip=True) if born_date_element else "N/A"

                    born_location_element = author_soup.find('span', class_='author-born-location')
                    born_location = born_location_element.get_text(strip=True) if born_location_element else "N/A"

                    # Extract author's description
                    description_element = author_soup.find('div', class_='author-description')
                    description = description_element.get_text(strip=True) if description_element else "N/A"

                    # Clean up description: remove "read more" and trim whitespace
                    description = re.sub(r'\s*read more\s*$', '', description).strip()

                    authors_data[author_name] = {
                        "fullname": author_name,
                        "born_date": born_date,
                        "born_location": born_location,
                        "description": description
                    }
                else:
                    print(f"Failed to retrieve author details for {author_name} from {author_full_url}")
                    authors_data[author_name] = {
                        "fullname": author_name,
                        "born_date": "N/A",
                        "born_location": "N/A",
                        "description": "N/A"
                    }
        page_num += 1

    # Save authors data to a JSON file
    with open('authors.json', 'w', encoding='utf-8') as f:
        json.dump(list(authors_data.values()), f, ensure_ascii=False, indent=4)
    print("Authors data saved to authors.json")

    # Save quotes data to a JSON file
    with open('quotes.json', 'w', encoding='utf-8') as f:
        json.dump(quotes_data, f, ensure_ascii=False, indent=4)
    print("Quotes data saved to quotes.json")


if __name__ == '__main__':
    scrape_quotes()
