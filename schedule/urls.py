from django.urls import path
from . import views

urlpatterns = [
    path('', views.camu_schedule, name='camu_schedule'),
]