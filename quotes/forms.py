# D:\HWPW10\quotes\form.py
# This file defines Django forms for creating and updating Author and Quote models.

from django import forms
from .models import Author, Quote, Tag

class AuthorForm(forms.ModelForm):
    """
    Form for creating and updating Author instances.
    """
    class Meta:
        model = Author # Associate this form with the Author model
        fields = ['fullname', 'born_date', 'born_location', 'description'] # Fields to include in the form
        widgets = {
            'fullname': forms.TextInput(attrs={'class': 'form-input'}),
            'born_date': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g., March 14, 1879'}),
            'born_location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g., Ulm, Germany'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 5}),
        }
        labels = {
            'fullname': 'Full Name',
            'born_date': 'Born Date',
            'born_location': 'Born Location',
            'description': 'Description',
        }

class QuoteForm(forms.ModelForm):
    """
    Form for creating and updating Quote instances.
    Allows selecting an existing author and multiple tags.
    """
    # Override the author field to use a dropdown for existing authors
    author = forms.ModelChoiceField(
        queryset=Author.objects.all().order_by('fullname'), # Queryset for authors, ordered alphabetically
        empty_label="Select an author", # Placeholder for the dropdown
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Author'
    )
    # Override the tags field to use a multiple select for existing tags
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all().order_by('name'), # Queryset for tags, ordered alphabetically
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-checkbox-multiple'}), # Use checkboxes for multiple selection
        label='Tags',
        required=False # Tags are optional
    )

    class Meta:
        model = Quote # Associate this form with the Quote model
        fields = ['quote', 'author', 'tags'] # Fields to include in the form
        widgets = {
            'quote': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 8}),
        }
        labels = {
            'quote': 'Quote Text',
        }

