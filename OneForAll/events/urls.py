from django.urls import path
from .views import *

urlpatterns = [

    path('', event_list, name='event_list'),

    path(
        'create/',
        create_event,
        name='create_event'
    ),

]