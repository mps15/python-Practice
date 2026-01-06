from django.urls import path

from .import views

urlpatterns = [

    path('members/details/<int:id>',views.details , name = 'details'),   # when i am create here details.html


    path('members/',views.members,name='members')

    
]