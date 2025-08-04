# D:\HWPW10\quotes\admin.py

from django.contrib import admin
from .models import Author, Tag, Quote # Import the models we just created

# Register your models here.
# This makes your models visible and manageable in the Django administration panel.

# Register the Author model
admin.site.register(Author)

# Register the Tag model
admin.site.register(Tag)

# Register the Quote model
admin.site.register(Quote)
