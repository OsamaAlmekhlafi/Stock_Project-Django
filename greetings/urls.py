from django.urls import path
from .views import GreetingView

from .views import *

urlpatterns = [
    path('greeting', GreetingView.as_view(), name='greeting'),
  
]
