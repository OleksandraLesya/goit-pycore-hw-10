# D:\HWPW10\users\views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy # New import

# New code block for logout
from django.contrib.auth import logout as logout_user
from django.contrib.auth.decorators import login_required

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    fields = '__all__'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('quotes:main')

def register(request):
    """
    This view function handles user registration.
    - If the request method is POST, it attempts to create a new user from the form data.
    - If the form is valid, the user is saved, and they are redirected to the login page.
    - If the method is GET, an empty registration form is displayed.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('users:login')  # Redirect to the login page
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

# New logout view
@login_required
def logout_view(request):
    logout_user(request)
    messages.info(request, "You have been logged out.")
    return redirect('quotes:main')
