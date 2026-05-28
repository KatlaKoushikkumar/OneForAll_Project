from django.urls import path
from .views import *

urlpatterns = [

    path('', announcement_list, name='announcement_list'),

    path(
        'create/',
        create_announcement,
        name='create_announcement'
    ),

]