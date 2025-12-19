from django.urls import path
from .views import analyze_data

urlpatterns = [
    path('', analyze_data),
]