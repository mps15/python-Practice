# we can create space from root directory

# i have to create my import path


from django.urls import path

from . import views

urlpatterns = [

    path('members/',views.members , name = 'members')
]