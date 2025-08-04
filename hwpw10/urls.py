# D:\HWPW10\hwpw10\urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quotes.urls')),
    path('users/', include('users.urls')),
    # Including Django's built-in authentication URLs under the 'accounts' path.
    # This provides views for password reset and other related features.
    path('accounts/', include('django.contrib.auth.urls')),
]
