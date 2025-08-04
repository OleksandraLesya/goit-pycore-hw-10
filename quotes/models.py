# D:\HWPW10\quotes\models.py

from django.db import models
from django.contrib.auth.models import User

# Model for Author
class Author(models.Model):
    # Full name of the author
    fullname = models.CharField(max_length=255, unique=True)
    # Date of birth of the author
    born_date = models.CharField(max_length=50)
    # Location of birth of the author
    born_location = models.CharField(max_length=255)
    # Description or biography of the author
    description = models.TextField()
    # Foreign key to the User model, representing the user who created this author.
    # on_delete=models.CASCADE means if the user is deleted, all their authors are also deleted.
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)

    class Meta:
        # Define the default ordering for authors by their full name
        ordering = ["fullname"]

    def __str__(self):
        # String representation of the Author object
        return self.fullname

# Model for Tag
class Tag(models.Model):
    # Name of the tag, must be unique
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        # Define the default ordering for tags by their name
        ordering = ["name"]

    def __str__(self):
        # String representation of the Tag object
        return self.name

# Model for Quote
class Quote(models.Model):
    # The actual text of the quote
    quote = models.TextField()
    # Foreign key to the Author model, representing the author of the quote
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    # Many-to-many relationship with the Tag model, allowing multiple tags per quote and vice versa
    tags = models.ManyToManyField(Tag)
    # Foreign key to the User model, representing the user who created this quote.
    # on_delete=models.CASCADE means if the user is deleted, all their quotes are also deleted.
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)

    class Meta:
        # Define the default ordering for quotes by their ID (or creation date, if added)
        ordering = ["-id"] # Using -id to get the most recent quotes first

    def __str__(self):
        # String representation of the Quote object (first 50 characters of the quote)
        return f"{self.quote[:50]}..." if len(self.quote) > 50 else self.quote
