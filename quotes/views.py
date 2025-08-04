# D:\HWPW10\quotes\views.py
# This file contains the view functions for the 'quotes' application,
# handling requests and rendering appropriate responses.

from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
# Import the decorator to ensure only authenticated users can access a view
from django.contrib.auth.decorators import login_required
# Import Count to aggregate and count related objects
from django.db.models import Count
# Import call_command to run a custom Django management command
from django.core.management import call_command
from .models import Author, Quote, Tag
from .forms import QuoteForm, AuthorForm


def main(request):
    """
    Displays the main page with a list of quotes using pagination.
    """
    quotes = Quote.objects.all().order_by('-id')  # Newest quotes first
    paginator = Paginator(quotes, 10)  # 10 quotes per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Fetch the top 10 most popular tags
    # We annotate each tag with the number of associated quotes (quote_count)
    # Then we order by this count in descending order and slice to get the top 10.
    top_tags = Tag.objects.annotate(
        quote_count=Count('quote')
    ).order_by('-quote_count')[:10]

    # Pass the quotes and top tags to the template
    return render(request, 'quotes/index.html', {'page_obj': page_obj, 'top_tags': top_tags})


def author_details(request, author_id):
    """
    Displays detailed information about a specific author,
    including all their quotes.
    """
    author = get_object_or_404(Author, pk=author_id)
    quotes = Quote.objects.filter(author=author).order_by('-id')
    return render(request, 'quotes/author_details.html', {'author': author, 'quotes': quotes})


def tag_quotes(request, tag_name):
    """
    Displays all quotes associated with a specific tag.
    """
    tag = get_object_or_404(Tag, name=tag_name)
    quotes = Quote.objects.filter(tags=tag).order_by('-id')
    return render(request, 'quotes/tag_quotes.html', {'tag': tag, 'quotes': quotes})


@login_required
def add_quote(request):
    """
    Handles form submission to add a new quote.
    On success, redirect to the main quotes page.
    """
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            # Don't save the form immediately to attach the user to the quote.
            new_quote = form.save(commit=False)
            # Assign the currently logged-in user to the new quote.
            new_quote.user = request.user
            new_quote.save()
            # Save the many-to-many relationship for tags.
            form.save_m2m()
            return redirect('quotes:main')
    else:
        form = QuoteForm()
    return render(request, 'quotes/add_quote.html', {'form': form})


@login_required
def add_author(request):
    """
    Handles form submission to add a new author.
    On success, redirect to the main quotes page.
    """
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            # Don't save the form immediately to attach the user to the author.
            new_author = form.save(commit=False)
            # Assign the currently logged-in user to the new author.
            new_author.user = request.user
            new_author.save()
            return redirect('quotes:main')
    else:
        form = AuthorForm()
    return render(request, 'quotes/add_author.html', {'form': form})


@login_required
def scrape_and_load(request):
    """
    A view to trigger the scraping management command.
    """
    # Call the custom management command 'scrape_and_load'
    call_command('scrape_and_load')
    # Redirect the user back to the main page after the command is finished
    return redirect('quotes:main')
