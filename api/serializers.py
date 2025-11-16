from rest_framework import serializers
from .models import (Rocket, 
                    LaunchSite, 
                    LaunchInformation, 
                    RocketManufacturer)

from . import logger

class RocketManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = RocketManufacturer
        fields = '__all__'


class LaunchSiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaunchSite
        fields = '__all__'


class RocketSerializer(serializers.ModelSerializer):

    manufacturer = RocketManufacturerSerializer(read_only=True)

    class Meta:
        model = Rocket
        fields = '__all__'


class LaunchInformationSerializer(serializers.ModelSerializer):

    rocket = RocketSerializer(read_only=True)
    launch_site = LaunchSiteSerializer(read_only=True)

    temp_rocket_name = serializers.CharField(write_only=True)
    temp_launch_site_name = serializers.CharField(write_only=True)

    class Meta:
        model = LaunchInformation
        fields = ('date', 'time', 'mission', 'url', 'rocket', 'launch_site', 
                  'temp_rocket_name', 'temp_launch_site_name')
    
    def create(self, validated_data):
        rocket_name = validated_data.pop('temp_rocket_name')
        launch_site_name = validated_data.pop('temp_launch_site_name')
        date = validated_data.get('date')
        time = validated_data.get('time')
        rocket_instance = Rocket.objects.filter(name=rocket_name).first()
        launch_site_instance = LaunchSite.objects.filter(name=launch_site_name).first()

        existing_instance = LaunchInformation.objects.filter(
            date=date, time=time, launch_site=launch_site_instance
            ).first()
        if existing_instance:
            logger.info('Launch Information, exists. Returning current entry')
            return existing_instance
        else:
            return LaunchInformation.objects.create(
                rocket=rocket_instance,
                launch_site=launch_site_instance,
                **validated_data
            )
    
    def create_list(self, validated_data):
        return [self.create(item) for item in validated_data]