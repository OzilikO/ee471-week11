"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path
from polls import views as polls_views

# Root URLconf: Django checks these patterns top to bottom for every request.
urlpatterns = [
    # JSON hello endpoint: GET /api/hello/?name=Ali
    path("api/hello/", polls_views.hello, name="api-hello"),
    # include(): any URL starting with "polls/" is passed to polls/urls.py
    # (with "polls/" cut off), so the app manages its own URLs.
    path("polls/", include("polls.urls")),
    # Built-in admin site at /admin/
    path("admin/", admin.site.urls),
]
