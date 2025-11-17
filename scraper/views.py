from django.shortcuts import render
from django.http.response import HttpResponse, HttpResponseNotAllowed
from rest_framework import status
from rest_framework.views import Response
from decouple import config
from . import tasks

# Create your views here.

def update_launches(request):
    if request.GET['key'] == config('API_KEY'):
        r = tasks.scrape_data_and_post('http://127.0.0.1:8000/api/launch-information/')
        return HttpResponse(f"<h1>{status.HTTP_201_CREATED} - Update Complete </h1>")
    return HttpResponse(f"<h1>{status.HTTP_401_UNAUTHORIZED} - Incorrect API Key </h1>")