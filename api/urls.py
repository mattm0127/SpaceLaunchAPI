from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register('rockets', views.RocketViewSet)
router.register('manufacturers', views.RocketManufacturerViewSet)
router.register('launch-sites', views.LaunchSiteViewSet)
router.register('launch-information', views.LaunchInformationViewSet, basename='launch_information')

urlpatterns = [
    path('', include(router.urls))
]