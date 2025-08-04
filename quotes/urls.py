# D:\HWPW10\quotes\urls.py
# This file defines the URL patterns for the 'quotes' application.

from django.urls import path
from . import views # Import the views from the current application

app_name = 'quotes' # Define the application namespace for easier URL referencing

urlpatterns = [
    # Path for the main page of the quotes application
    # This will display a list of all quotes
    path('', views.main, name='main'),
    # Path for displaying quotes by a specific author
    path('author/<int:author_id>/', views.author_details, name='author_details'),
    # Path for displaying quotes by a specific tag
    path('tag/<str:tag_name>/', views.tag_quotes, name='tag_quotes'),
    # Path for adding a new quote
    path('add_quote/', views.add_quote, name='add_quote'),
    # Path for adding a new author
    path('add_author/', views.add_author, name='add_author'),
    # Path to trigger the scraping and loading of data
    path('scrape/', views.scrape_and_load, name='scrape'),
]
