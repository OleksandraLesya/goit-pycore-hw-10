# D:\HWPW10\quotes\data_load_script.py

import os
import django
import json
import sys # Import the sys module

# Add the project root to the Python path
# This ensures that Django can find the 'hwpw10' settings module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set up Django environment
# This is crucial for the script to be able to access Django models
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hwpw10.settings')
django.setup()

# Import models after Django setup
from quotes.models import Author, Tag, Quote

def load_data():
    """
    Loads authors and quotes data from JSON files into the Django database.
    """
    print("Starting data loading process...")

    # Load authors data
    try:
        with open('authors.json', 'r', encoding='utf-8') as f:
            authors_data = json.load(f)
        print(f"Loaded {len(authors_data)} authors from authors.json")
    except FileNotFoundError:
        print("Error: authors.json not found. Please run scraping_script.py first.")
        return
    except json.JSONDecodeError:
        print("Error: Could not decode authors.json. Check file integrity.")
        return

    # Create Author objects
    for author_info in authors_data:
        # Use get_or_create to avoid creating duplicate authors
        author, created = Author.objects.get_or_create(
            fullname=author_info['fullname'],
            defaults={
                'born_date': author_info.get('born_date', 'N/A'),
                'born_location': author_info.get('born_location', 'N/A'),
                'description': author_info.get('description', 'N/A')
            }
        )
        if created:
            print(f"Created author: {author.fullname}")
        else:
            print(f"Author already exists: {author.fullname}")

    # Load quotes data
    try:
        with open('quotes.json', 'r', encoding='utf-8') as f:
            quotes_data = json.load(f)
        print(f"Loaded {len(quotes_data)} quotes from quotes.json")
    except FileNotFoundError:
        print("Error: quotes.json not found. Please run scraping_script.py first.")
        return
    except json.JSONDecodeError:
        print("Error: Could not decode quotes.json. Check file integrity.")
        return

    # Create Quote and Tag objects
    for quote_info in quotes_data:
        # Get or create author
        try:
            author = Author.objects.get(fullname=quote_info['author'])
        except Author.DoesNotExist:
            print(f"Warning: Author '{quote_info['author']}' not found for quote. Skipping quote.")
            continue # Skip this quote if author is not found

        # Create or get tags
        tag_objects = []
        for tag_name in quote_info['tags']:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            if created:
                print(f"Created tag: {tag.name}")
            tag_objects.append(tag)

        # Create the quote
        quote, created = Quote.objects.get_or_create(
            quote=quote_info['quote'],
            author=author,
            # For ManyToManyField, you add them after the quote is created
        )
        if created:
            quote.tags.set(tag_objects) # Set tags for the quote
            print(f"Created quote by {author.fullname}: {quote.quote[:50]}...")
        else:
            print(f"Quote by {author.fullname} already exists: {quote.quote[:50]}...")
            # If quote already exists, ensure tags are still correctly set
            quote.tags.set(tag_objects)


    print("Data loading process completed.")

if __name__ == '__main__':
    load_data()
