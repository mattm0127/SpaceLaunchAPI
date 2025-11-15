from django.contrib import admin
from .models import Rocket, RocketManufacturer, LaunchSite, LaunchInformation

# Register your models here.

admin.site.register(Rocket)
admin.site.register(RocketManufacturer)
admin.site.register(LaunchSite)
admin.site.register(LaunchInformation)