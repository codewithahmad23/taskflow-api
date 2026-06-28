from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router automatically URLs banata hai ViewSet ke liye
router = DefaultRouter()
router.register('', views.OrganizationViewSet, basename='organization')

urlpatterns = [
    path('', include(router.urls)),
]