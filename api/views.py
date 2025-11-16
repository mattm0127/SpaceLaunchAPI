from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.views import APIView, status

from .models import (
    Rocket, 
    LaunchSite, 
    LaunchInformation, 
    RocketManufacturer
)
from .serializers import (
    RocketSerializer,
    RocketManufacturerSerializer,
    LaunchSiteSerializer,
    LaunchInformationSerializer
)

# Create your views here.

class RocketViewSet(viewsets.ModelViewSet):
    queryset = Rocket.objects.all()
    serializer_class = RocketSerializer

class RocketManufacturerViewSet(viewsets.ModelViewSet):
    queryset = RocketManufacturer.objects.all()
    serializer_class = RocketManufacturerSerializer

class LaunchSiteViewSet(viewsets.ModelViewSet):
    queryset = LaunchSite.objects.all()
    serializer_class = LaunchSiteSerializer

class LaunchInformationViewSet(viewsets.ModelViewSet):
        
    queryset = LaunchInformation.objects.all()
    serializer_class = LaunchInformationSerializer

    def create(self, request):
        final_data = []

        if not isinstance(request.data, list):
            return Response(
                {'detail': 'Expected a list of Launch objects.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        for item in request.data:
            if not isinstance(item, dict):
                return Response(
                    {'detail': 'List contains invalid non-object entry'},
                    status=status.HTTP_400_BAD_REQUEST)
            try:
                rocket_name = item['rocket']['name']
                launch_site_name = item['launch_site']['name']
                launch_data = item['launch_information']
                launch_data['temp_rocket_name'] = rocket_name
                launch_data['temp_launch_site_name'] = launch_site_name

                final_data.append(launch_data)
            except KeyError as e:
                return Response(
                    {'detail': f'Malformed data entry: Missing key {e}'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer = LaunchInformationSerializer(data=final_data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)