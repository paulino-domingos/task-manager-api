from django.urls import path
from . import views


app_name = 'accounts'

urlpatterns = [
    # register
    path('register/', views.RegisterView.as_view(), name='register'),

    # me 
    path('me/', views.MeView.as_view(), name='me'),

]
