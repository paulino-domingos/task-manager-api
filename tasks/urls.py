from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router 
router = DefaultRouter()

# register viewset
router.register('tasks', views.TaskviewSet, basename='task')

urlpatterns = [
    path('', include(router.urls)),
]
