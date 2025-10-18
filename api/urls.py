from django.urls import path
from . import views

urlpatterns = [
    path('me/', views.profile_endpoint, name='profile'),
    path('', views.home_view, name='home'),
]