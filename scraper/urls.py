from django.urls import path
from . import views

urlpatterns = [
    path('scrape', view=views.update_launches)
]   