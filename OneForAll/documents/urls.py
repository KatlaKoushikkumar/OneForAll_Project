from django.urls import path
from .views import *

urlpatterns = [

    path('', document_list, name='document_list'),

]