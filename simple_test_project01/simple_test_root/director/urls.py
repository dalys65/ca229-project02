from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='director_index'),
    path('spinoff/', views.SpinOffList.as_view(), name='SpinOffList'),
    path('create_spinoff', views.AddSpinOff.as_view(), name="createspinoff"),
]