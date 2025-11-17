from django.db import models

# Create your models here.
class Rocket(models.Model):
    name = models.CharField(max_length=255, unique=True)
    manufacturer = models.ForeignKey('RocketManufacturer', on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class LaunchSite(models.Model):
    name = models.CharField(max_length=255, unique=True)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.name} - {self.country}"

class RocketManufacturer(models.Model):
    name = models.CharField(max_length=255)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class LaunchInformation(models.Model):
    rocket = models.ForeignKey('Rocket', on_delete=models.CASCADE)
    launch_site = models.ForeignKey('LaunchSite', on_delete=models.CASCADE)
    date = models.DateField(null=True)
    time = models.TimeField(null=True)
    mission = models.CharField(max_length=255)
    description = models.TextField(max_length=1000, null=True)
    url = models.URLField()

    def __str__(self):
        return f"{self.date}: {self.rocket.name} - {self.mission}"