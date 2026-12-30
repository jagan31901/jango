from django.urls import path
from . import views

app_name = "posts"  # <-- Registers the 'posts' namespace

urlpatterns = [
    path("", views.post_list, name="list"),  # <-- Matches {% url 'posts:list' %}
]
