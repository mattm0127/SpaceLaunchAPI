from django.shortcuts import render
from django.http.response import HttpResponse
from rest_framework import status
from decouple import config
from . import tasks

# Create your views here.

def update_launches(request):
    if request.GET['key'] == config('API_KEY'):
        r = tasks.scrape_data_and_post('http://macorapp.net/api/launch-information/')
        return HttpResponse(r)
    return HttpResponse('Incorrect API Key', status.HTTP_401_UNAUTHORIZED)