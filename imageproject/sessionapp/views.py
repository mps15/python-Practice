from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def set_session(request):

    request.session['user_name'] = 'Mohit Prakash Singh.'

    return HttpResponse("Session Variable 'user_name' set to 'Mohit Prakash Singh.'")

